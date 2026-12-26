"""Generated-only M7.4 sensor, model selection and Android packaging checks."""

import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import numpy as np

from ml import datasets as ds, sim_experiment as exp, sim_export as export
from ml import sim_model as net, sim_motion as sim, verify_mobile_apk as apk
from tests.tool.test_mobile_apk import MANIFEST


def sensors(basis):
    t = np.arange(601, dtype=np.int64) * sim.STEP_NS
    a = np.tile([2., -1., .5], (len(t), 1)) + sim.GRAVITY
    g = np.tile([.12, -.07, .25], (len(t), 1))
    return (t, a @ basis.T), (t, g @ basis.T)


class MotionTests(unittest.TestCase):
    def test_known_mount_including_quarter_turn_and_tilt(self):
        expected = np.tile([[2.], [-1.], [.5], [.25]], (1, 600))
        for yaw in (0, np.pi / 2, -np.pi / 2, np.pi):
            basis = sim.rotation(yaw, .22, -.46)
            x, quality = sim.extract(*sensors(basis), basis, stable=True)
            np.testing.assert_allclose(x, expected, atol=1e-6)
            self.assertEqual(quality[0]["interpolated"], 0)
            self.assertTrue(x.flags.c_contiguous)
            self.assertEqual(x.dtype, np.float32)

    def test_missing_moving_reflected_or_malformed_mount_rejected(self):
        raw = sensors(np.eye(3))
        for bad in (None, np.eye(2), np.diag([-1, 1, 1]), 2*np.eye(3), np.full((3, 3), np.nan)):
            with self.assertRaisesRegex(ds.InvalidDataset, "mount"):
                sim.extract(*raw, bad, stable=True)
        with self.assertRaisesRegex(ds.InvalidDataset, "mount"):
            sim.extract(*raw, np.eye(3), stable=False)

    def test_gaps_quality_and_nonfinite_or_invalid_clocks(self):
        (t, a), gyro = sensors(np.eye(3))
        for n in (4, 5):
            keep = np.ones(len(t), bool)
            keep[10:10+n] = False
            raw = (t[keep], a[keep])
            if n == 4:
                _, (q, _) = sim.extract(raw, gyro, np.eye(3), stable=True)
                self.assertEqual(q, {"interpolated": 4, "max_bracket_ns": 50_000_000, "max_lookahead_ns": 40_000_000})
            else:
                with self.assertRaisesRegex(ds.InvalidDataset, "bracket"):
                    sim.extract(raw, gyro, np.eye(3), stable=True)
        for invalid in ((t[:-1], a[:-1]), (t[::-1], a), (t * 0, a), (t, np.full_like(a, np.inf))):
            with self.assertRaises(ds.InvalidDataset):
                sim.interpolate(*invalid)

    def test_generator_is_repeatable_and_groups_do_not_leak(self):
        x, y, q = sim.corpus("selection")
        self.assertEqual(x.shape, (120, 4, 600))
        np.testing.assert_array_equal(np.bincount(y), [20] * 6)
        self.assertGreater(q["interpolated_sensor_ticks"], 0)
        self.assertEqual(exp.corpus_digest((x, y, q)), exp.corpus_digest(sim.corpus("selection")))
        with patch.dict(sim.GROUPS, {"test": (0,)}), self.assertRaisesRegex(ds.InvalidDataset, "group"):
            sim.corpus("train")
        with self.assertRaises(ds.InvalidDataset):
            sim.corpus("test")
        with self.assertRaises(ds.InvalidDataset):
            sim.corpus("calibration", "noise")


class SyntheticModelTests(unittest.TestCase):
    def test_calibration_and_metrics(self):
        y = np.arange(6)
        logits = np.eye(6) * 3
        logits[0, 1] = 7
        fit = net.fit_temperature(logits, y)
        self.assertLessEqual(fit["nll_after"], fit["nll_before"])
        stats = net.metrics(y, logits, fit["temperature"])
        self.assertEqual(stats["background_errors"], 1)
        self.assertAlmostEqual(stats["macro_f1"], (4 + 2/3) / 6)
        for t in (0, float("nan"), 101):
            with self.assertRaises(ds.InvalidDataset):
                net.log_probabilities(logits, t)

    def test_pretest_selection_does_not_consume_final_or_hide_failures(self):
        ok = {"fp32_max_logit_error": .0001,
              export.STATIC: {"max_probability_error": .05, "macro_f1_loss": .02},
              export.WEIGHTS: {"max_probability_error": 0., "macro_f1_loss": 0.}}
        rows = {k: copy.deepcopy(ok) for k in ("train", "calibration", "selection")}
        self.assertEqual(exp.choose(rows)[0], export.STATIC)
        rows["train"][export.STATIC]["max_probability_error"] = .05001
        self.assertEqual(exp.choose(rows), (export.WEIGHTS, {export.STATIC: False, export.WEIGHTS: True}))
        rows["selection"][export.WEIGHTS]["macro_f1_loss"] = .021
        self.assertFalse(any(exp.choose(rows)[1].values()))
        with self.assertRaises(ds.InvalidDataset):
            exp.choose({**rows, "test": ok})

    def test_failure_and_collision_never_publish_over_existing_results(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(exp, "OUTPUT_ROOT", Path(tmp)):
            with patch.object(exp, "experiment", side_effect=RuntimeError("failed")):
                with self.assertRaises(RuntimeError):
                    exp.run("failed")
            self.assertEqual(list(Path(tmp).iterdir()), [])
            (Path(tmp) / (sim.VERSION + "-old")).mkdir()
            for bad in ("../bad", "old"):
                with self.assertRaises(ds.InvalidDataset):
                    exp.run(bad)


class PackagingTests(unittest.TestCase):
    def test_simulated_abi_is_explicit_and_probes_must_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "manifest.xml"
            manifest.write_text(MANIFEST.replace("<manifest ", '<manifest android:versionName="eventnet-sim-v1" '))
            for name in export.mobile.MODEL_FILES.values():
                (root / name).write_bytes(b"demo")
            sessions = {"fp32": None, export.WEIGHTS: None}
            with patch.object(net, "ort_logits", return_value=np.zeros((8, 6))):
                export.write_fixtures(root, sessions, export.WEIGHTS, 1., False)
            fixture = json.loads((root / "fixtures.json").read_bytes())
            archive = root / "sim.apk"
            with zipfile.ZipFile(archive, "w") as z:
                for name in ("fixtures.json", *export.mobile.MODEL_FILES.values()):
                    z.write(root / name, "assets/" + name)
                for lib in ("libonnxruntime.so", "libonnxruntime4j_jni.so"):
                    z.writestr("lib/x86_64/" + lib, b"demo")
            result = apk.verify(archive, manifest, "x86_64")
            self.assertEqual(result["apk_sha256"], hashlib.sha256(archive.read_bytes()).hexdigest())
            for target in (None, "arm64-v8a", "x86"):
                with self.assertRaises(ValueError):
                    apk.verify(archive, manifest, target)
            for key, value in (("shape", [1, 6, 7]), ("production_eligible", True), ("quantization", "other")):
                with self.assertRaises(ValueError):
                    apk.verify_simulated({**fixture, key: value})
            fixture["cases"][0]["features_nct"][0] = .5
            with self.assertRaisesRegex(ValueError, "digest"):
                apk.verify_simulated(fixture)
