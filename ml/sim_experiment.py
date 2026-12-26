"""Reproducible, generated-only EventNet training and mobile export. No production admission."""
import argparse
from pathlib import Path
import platform
import re
import tempfile

import torch
import numpy as np

from . import datasets as ds, mobile_export as mobile, sim_export, sim_model, sim_motion

OUTPUT_ROOT = ds.ROOT / "ml/checkpoints"
FILES = ("sim_experiment.py", "sim_export.py", "sim_model.py", "sim_motion.py", "calibration.py",
         "datasets.py", "eventnet.py", "mobile_export.py", "requirements-eventnet.txt", "requirements-mobile.txt")


def corpus_digest(split):
    x, y, _ = split
    return ds.sha256(x.astype("<f4").tobytes() + y.astype("<i8").tobytes())


def choose(reports):
    ds.require(set(reports) == {"train", "calibration", "selection"}, "pre-test partitions only")
    gates = {kind: all(sim_model.passes(r, kind) for r in reports.values()) for kind in sim_export.VARIANTS}
    # If both fail, still benchmark the fallback for diagnostic purposes.
    return (sim_export.STATIC if gates[sim_export.STATIC] else sim_export.WEIGHTS), gates


def experiment(root):
    ds.require(torch.__version__ == "2.15.0+cpu" and mobile.ort.__version__ == mobile.RUNTIME_VERSION,
               "use pinned mobile CPU environment")
    splits = {k: sim_motion.corpus(k) for k in ("train", "calibration", "selection")}
    hashes = {k: corpus_digest(s) for k, s in splits.items()}
    model = sim_model.fit(splits["train"])
    x, y, _ = splits["calibration"]
    calibration = sim_model.fit_temperature(sim_model.torch_logits(model, x), y)
    temperature = calibration["temperature"]
    checkpoint = ds.canonical_json({"version": sim_motion.VERSION, "config": sim_model.CONFIG,
                                    "temperature": temperature, "class_order": sim_motion.CLASSES,
                                    "state": {k: v.tolist() for k, v in model.state_dict().items()}})
    (root / "checkpoint.json").write_bytes(checkpoint)
    paths = sim_export.export(root, model, splits["train"][0])
    sessions = {kind: mobile.session(path) for kind, path in paths.items()}
    pre = {k: sim_model.assess(s, model, sessions, temperature) for k, s in splits.items()}
    selected, gates = choose(pre)
    exports = {k: ds.sha256(paths[k].read_bytes()) for k in sim_export.VARIANTS}
    paths[selected].rename(root / mobile.MODEL_FILES["int8"])
    final_sessions = {k: sessions[k] for k in ("fp32", selected)}
    tests = {}
    for condition in sim_motion.STRESSES:
        split = sim_motion.corpus("test", condition)
        hashes["test_" + condition] = corpus_digest(split)
        tests[condition] = sim_model.assess(split, model, final_sessions, temperature)
    passed = gates[selected] and all(sim_model.passes(r, selected) for r in tests.values())
    assets = sim_export.write_fixtures(root, sessions, selected, temperature, passed)
    return {
        "version": sim_motion.VERSION, "status": "synthetic_experiment", "production_eligible": False,
        "feature_schema": "synthetic_forward_left_up_mps2_yaw_radps_100hz_v1",
        "class_order": sim_motion.CLASSES, "config": sim_model.CONFIG, "groups": sim_motion.GROUPS,
        "parameters": sum(p.numel() for p in model.parameters()), "corpus_sha256": hashes,
        "checkpoint_sha256": ds.sha256(checkpoint), "quantized_exports_sha256": exports,
        "code_sha256": {f: ds.sha256(Path(__file__).with_name(f).read_bytes().replace(b"\r\n", b"\n"))
                        for f in FILES},
        "runtime": {"python": platform.python_version(), "os": platform.system(), "torch": torch.__version__,
                    "numpy": np.__version__, "onnx": mobile.onnx.__version__, "ort": mobile.ort.__version__,
                    "threads": 1, "device": "cpu"},
        "calibration": calibration, "pre_test": pre, "pre_test_gates": gates, "chosen": selected,
        "numerical_limits": mobile.GATES, "synthetic_numerical_pass": passed, "paired_test": tests, **assets,
        "field": {"drivers": 0, "reviewed_hours": 0, "macro_f1": None, "severe_pr_auc": None,
                  "false_severe_per_hour": None, "calibration": None, "battery": None,
                  "detection_latency": None, "native_input_parity": None},
    }


def run(name):
    ds.require(re.fullmatch(r"[a-z0-9][a-z0-9-]{0,47}", name), "invalid run name")
    ds.require(not any(p.is_symlink() or p.is_junction() for p in (OUTPUT_ROOT, *OUTPUT_ROOT.parents)),
               "output links forbidden")
    target = OUTPUT_ROOT / f"{sim_motion.VERSION}-{name}"
    ds.require(not target.exists() and not target.is_symlink(), "run already exists")
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".sim-", dir=OUTPUT_ROOT) as tmp:
        staging = Path(tmp) / "run"
        staging.mkdir()
        report = experiment(staging)
        (staging / "report.json").write_bytes(ds.canonical_json(report))
        staging.rename(target)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-name", required=True)
    result = run(parser.parse_args().run_name)
    print(ds.canonical_json({k: result[k] for k in ("chosen", "synthetic_numerical_pass",
                            "pre_test_gates", "calibration", "models", "production_eligible")}).decode())
