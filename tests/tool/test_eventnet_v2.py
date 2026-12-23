"""Generated-only checks for the isolated motion forecast. No public or private traces."""

import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

from ml import datasets as ds
from ml import eventnet_v2 as pilot
from ml import eventnet_v2_sources as src
from ml.qualify_eventnet_sources import InvalidSource


SPLIT = {"split_type": "cross_driver", "train": ["a"], "val": ["b"], "test": ["c"],
         "train_routes": ["1"], "val_routes": ["2"], "test_routes": ["3"]}
ROUTES = (b"route_id,driver_id,has_imu,duration_sec,vehicle_model,device_type\n"
          b"1,a,1,30,One,Type\n2,b,0,10,Unknown,Type\n3,c,1,12,One,Unknown\n")
FOLDERS = [{"id": 1, "parent_id": None, "name": "original_data"},
           {"id": 2, "parent_id": None, "name": "processed_data"},
           {"id": 3, "parent_id": 1, "name": "example"},
           {"id": 4, "parent_id": 2, "name": "example"}]
INVENTORY = [{"session": "example", "signal": name, "bytes": 9, "sha256": ds.sha256(name.encode())}
             for name in src.Q_SIGNALS]


def stream(count=611, skip=(), offset=0):
    header = "time,seconds_elapsed,y,z,x\n"
    lines = [f"{i * src.STEP},{i / 100},{i + 1},{i + 2},{i + offset}\n"
             for i in range(count) if i not in skip]
    return (header + "".join(lines) + "incomplete").encode()


class SourceTests(unittest.TestCase):
    def test_split_matches_routes_and_unknown_is_not_a_shared_category(self):
        roles = src.audit_baton(SPLIT, ROUTES)
        self.assertEqual(roles["val"]["imu_listed"], 0)
        self.assertEqual(roles["val"]["vehicle_model"]["unknown_routes"], 1)
        self.assertEqual(roles["test"]["vehicle_model"]["categories_shared_with_train"], 1)
        self.assertEqual(roles["test"]["device_type"]["categories_shared_with_train"], 0)

    def test_split_leakage_and_incomplete_assignments_rejected(self):
        for change in ({"test": ["a"]}, {"test_routes": ["2"]}, {"train": ["a", "a"]},
                       {"val": ["d"]}, {"val_routes": ["4"]}, {"split_type": "random"}):
            with self.subTest(change=change), self.assertRaises(InvalidSource):
                src.audit_baton({**SPLIT, **change}, ROUTES)
        for data in (ROUTES + b"4,d,1,9,V,D\n", ROUTES + b"2,b,1,9,V,D\n",
                     ROUTES.replace(b"30", b"nan")):
            with self.assertRaises(InvalidSource):
                src.audit_baton(SPLIT, data)

    def test_catalog_does_not_infer_missing_instruments(self):
        self.assertEqual(src.audit_qbrake(FOLDERS, INVENTORY)["all_four_listed"], 1)
        partial = src.audit_qbrake(FOLDERS, INVENTORY[:1])
        self.assertEqual((partial["all_four_listed"], partial["phone_only"]), (0, 1))
        with self.assertRaises(InvalidSource):
            src.audit_qbrake(FOLDERS, INVENTORY + INVENTORY[:1])
        repeated = copy.deepcopy(INVENTORY)
        repeated[1]["sha256"] = repeated[0]["sha256"]
        with self.assertRaises(InvalidSource):
            src.audit_qbrake(FOLDERS, repeated)
        with self.assertRaises(InvalidSource):
            src.audit_qbrake(FOLDERS[:-1], INVENTORY)

    def test_partial_line_axis_order_stride_and_future_boundary(self):
        accel = src.read_prefix(stream(711))
        gyro = src.read_prefix(stream(711, offset=1000))
        x, y, summary = src.forecast_windows(accel, gyro)
        self.assertEqual(x.shape, (2, 6, 600))
        np.testing.assert_array_equal(x[0, :, 0], [1, 2, 3, 1001, 2, 3])
        self.assertEqual(x[0, 0, -1], 600)
        self.assertEqual(x[1, 0, 0], 101)
        np.testing.assert_array_equal(y[:, 0], [605.5, 705.5])
        self.assertFalse(summary["native_quality_verified"])

    def test_gap_and_future_lookahead_are_excluded(self):
        accel = src.read_prefix(stream())
        x, _, _ = src.forecast_windows(accel, src.read_prefix(stream(skip=range(1, 5))))
        self.assertEqual(x[0, 3, 0], 1)
        for skipped in (range(1, 6), range(602, 607), [600]):
            with self.subTest(skipped=skipped), self.assertRaisesRegex(InvalidSource, "no_supported"):
                src.forecast_windows(accel, src.read_prefix(stream(skip=skipped)))

    def test_clock_mismatch_and_malformed_measurements(self):
        a = src.read_prefix(stream())
        with self.assertRaisesRegex(InvalidSource, "clock_disagreement"):
            src.forecast_windows(a, (a[0], a[1] + 0.01, a[2]))
        for bad in (b"0,0,1,2,3", b"10000000,0,1,2,3", b"10000000,0.01,nan,2,3"):
            with self.assertRaises(InvalidSource):
                src.read_prefix(b"time,seconds_elapsed,y,z,x\n0,0,1,2,3\n" + bad + b"\n")

    def test_degenerate_axis_rejected(self):
        with self.assertRaisesRegex(ds.InvalidDataset, "constant"):
            pilot.fit(np.zeros((1, 6, 600), np.float32), np.zeros((1, 6), np.float32))


class PilotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        blobs = {
            "baton-split.json": ds.canonical_json(SPLIT), "baton-routes.csv": ROUTES,
            "qbrake-folders.json": ds.canonical_json(FOLDERS),
            "qbrake-sensors.json": ds.canonical_json(INVENTORY),
            "interesting-TotalAcceleration.csv.prefix": stream(711),
            "interesting-Gyroscope.csv.prefix": stream(711, offset=20),
        }
        for name, data in blobs.items():
            (self.root / name).write_bytes(data)
        profile = self.root / "inputs.json"
        pins = {name: [len(data), ds.sha256(data)] for name, data in blobs.items()}
        profile.write_bytes(ds.canonical_json({"version": src.VERSION, "inputs": pins}))
        self.enterContext(patch.object(src, "PROFILE", profile))
        self.enterContext(patch.object(pilot, "OUTPUT_ROOT", self.root / "runs"))

    def test_digest_and_name_fail_closed(self):
        with self.assertRaises(ds.InvalidDataset):
            pilot.run(self.root, "../replace")
        (self.root / "baton-routes.csv").write_bytes(ROUTES.replace(b"30", b"31"))
        with self.assertRaisesRegex(InvalidSource, "source_digest"):
            pilot.run(self.root, "invalid")
        self.assertFalse(pilot.OUTPUT_ROOT.exists())

    def test_failed_export_publishes_nothing(self):
        with patch.object(pilot, "export", side_effect=RuntimeError("export failed")):
            with self.assertRaises(RuntimeError):
                pilot.run(self.root, "invalid")
        self.assertEqual(list(pilot.OUTPUT_ROOT.iterdir()), [])

    def test_repeatable_development_fit_and_both_exports(self):
        report = pilot.run(self.root, "one")
        src.PROFILE.write_bytes(src.PROFILE.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(pilot.run(self.root, "two"), report)
        path = pilot.OUTPUT_ROOT / (src.VERSION + "-one")
        self.assertEqual(json.loads((path / "report.json").read_bytes()), report)
        with self.assertRaisesRegex(ds.InvalidDataset, "already exists"):
            pilot.run(self.root, "one")
        self.assertEqual(report["training_sources"], ["InterestingITS"])
        self.assertEqual(report["holdout_windows"], 0)
        self.assertFalse(report["production_eligible"])
        self.assertFalse(report["acceptance"]["eligible"])
        self.assertIsNone(report["acceptance"]["probability_drift"])
        self.assertIsNone(report["acceptance"]["heldout_macro_f1"])
        exports = report["development_export"]
        self.assertLess(exports["forecast-fp32.onnx"]["max_abs_error_vs_torch"], 1e-4)
        self.assertTrue(np.isfinite(exports["forecast-int8.onnx"]["max_abs_error_vs_torch"]))
        for name, info in exports.items():
            graph = (path / name).read_bytes()
            self.assertNotIn(b"pkg.torch.onnx.stack_trace", graph)
            self.assertNotIn(str(ds.ROOT).encode(), graph)
            self.assertEqual(ds.sha256(graph), info["sha256"])


if __name__ == "__main__":
    unittest.main()
