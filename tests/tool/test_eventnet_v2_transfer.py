"""Generated clocks, observations and interval scores for the transfer diagnostic."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock

import numpy as np

from ml import eventnet_v2_transfer as probe
from ml.qualify_eventnet_sources import InvalidSource


CUT = probe.WARMUP + probe.FUTURE + probe.HISTORY
MEAN = np.arange(6).reshape(1, 6, 1)
SCALE = np.full_like(MEAN, 2)


def channels(skip=()):
    ticks = np.arange(CUT + 21)
    ticks = ticks[~np.isin(ticks, skip)]
    axes = np.repeat(ticks[:, None], 3, axis=1).astype(float)
    return [(ticks * probe.STEP, axes), (ticks * probe.STEP, axes + 3)]


def sessions():
    return {name: Mock(run=Mock(return_value=[np.full((1, 6), value)]))
            for name, value in (("fp32", 0.0), ("int8", 0.25))}


class TransferTests(unittest.TestCase):
    def test_warmup_and_history_exclude_their_future(self):
        trip = channels()
        models = sessions()
        support, scores, rejected, worst = probe.compare(trip, MEAN, SCALE, models)
        self.assertEqual((rejected, worst), (0, 0.25))
        np.testing.assert_array_equal(support, np.array([[CUT, CUT+10], [CUT+10, CUT+20]]) * probe.STEP)
        prefix = np.arange(1, probe.WARMUP + 1)
        last = (CUT - prefix.mean()) / prefix.std()
        first_call = models["fp32"].run.call_args_list[0]
        x = first_call.args[1]["features"]
        self.assertEqual((x.shape, x.dtype), ((1, 6, 600), np.float32))
        np.testing.assert_allclose(x[:, :, -1:], MEAN + last * SCALE, rtol=1e-6)
        self.assertAlmostEqual(scores[0, 0], (10 / prefix.std()) ** 2)
        self.assertEqual(scores[0, 1], scores[0, 3])
        trip[0][1][CUT + 1:] += 5000
        altered = sessions()
        _, changed, _, _ = probe.compare(trip, MEAN, SCALE, altered)
        np.testing.assert_array_equal(x, altered["fp32"].run.call_args_list[0].args[1]["features"])
        self.assertGreater(changed[0, 1], scores[0, 1])

    def test_shared_raw_observation_disqualifies_prediction(self):
        support, _, rejected, _ = probe.compare(channels([CUT]), MEAN, SCALE, sessions())
        self.assertEqual(rejected, 1)
        self.assertEqual(support.tolist(), [[(CUT + 10) * probe.STEP, (CUT + 20) * probe.STEP]])

    def test_gaps_constant_warmup_and_invalid_forecast_fail_closed(self):
        with self.assertRaisesRegex(InvalidSource, "oversized_bracket"):
            probe.grid_values(channels(range(10, 15)))
        constant = channels()
        constant[1][1][:probe.WARMUP + 1, 0] = 0
        with self.assertRaisesRegex(InvalidSource, "invalid_warmup"):
            probe.grid_values(constant)
        with self.assertRaisesRegex(InvalidSource, "pilot_normalizer"):
            probe.compare(channels(), MEAN, SCALE * 0, sessions())
        models = sessions()
        models["int8"].run.return_value = [np.full((1, 6), np.nan)]
        with self.assertRaisesRegex(InvalidSource, "invalid_forecast"):
            probe.compare(channels(), MEAN, SCALE, models)

    def test_equal_interval_weights_and_half_credit_for_ties(self):
        support = np.array([[0, 1], [1, 2], [2, 3], [3, 4], [4, 6]])
        scores = np.repeat(np.array([[0], [4], [1], [2], [100]]), 4, axis=1)
        result = probe.interval_summary(support, scores, [(0, 2, "0"), (2, 3, "4"), (3, 4, "1"), (4, 5, "2")])
        self.assertEqual(result["covered_intervals"], 3)
        self.assertEqual(result["unassigned_targets"], 1)
        self.assertEqual(result["pairs"], 2)
        self.assertEqual(set(result["maneuver_rank_fraction"].values()), {0.25})

    def test_no_synthetic_controls_from_unannotated_time(self):
        support = np.array([[0, 1], [1, 2]])
        for labels in ([], [(0, 1, "4")], [(1, 2, "0")]):
            result = probe.interval_summary(support, np.ones((2, 4)), labels)
            self.assertEqual(result["pairs"], 0)
            self.assertEqual(set(result["maneuver_rank_fraction"].values()), {None})

    def test_pinned_references_and_changed_input_rejection(self):
        probe.pinned_json(probe.streams.PROFILE, probe.PROFILE_HASH)
        report = probe.ds.ROOT / "docs/reference/eventnet-v2-pilot-01-result.json"
        probe.pinned_json(report, probe.PILOT_HASH)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "checkpoint.json").write_bytes(b"x" * 52462)
            with self.assertRaisesRegex(InvalidSource, "source_digest"):
                probe.run(root, root)
            (root / probe.LABEL_FILE).write_bytes(b"changed")
            with self.assertRaisesRegex(InvalidSource, "source_size"):
                probe.read_labels(root)


if __name__ == "__main__":
    unittest.main()
