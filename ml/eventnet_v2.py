"""Offline EventNet v2 development pilot. No event labels or production interface."""

import argparse
from pathlib import Path
import platform
import re
import tempfile

import numpy as np
import onnx
import torch
from torch import nn
from torch.nn import functional as F

from . import datasets as ds
from . import eventnet_v2_sources as sources
from . import mobile_export as mobile
from .eventnet import CausalBlock

CONFIG = {
    "seed": 7402, "threads": 1, "width": 8, "dilations": [1, 2, 4, 8, 16, 32],
    "optimizer": "Adam", "full_batch_steps": 20, "learning_rate": 0.01,
    "input": ["TotalAcceleration." + a for a in "xyz"] + ["Gyroscope." + a for a in "xyz"],
    "history": sources.HISTORY, "future": sources.FUTURE, "step_ns": sources.STEP,
    "hop_ns": sources.HOP, "max_bracket_ns": sources.MAX_GAP,
    "target": "standardized_future_axis_mean", "normalization": "development_history_population",
}
OUTPUT_ROOT = ds.ROOT / "ml/checkpoints"
FILES = ("eventnet_v2.py", "eventnet_v2_sources.py", "eventnet.py", "mobile_export.py",
         "datasets.py", "qualify_eventnet_sources.py", "stream_feasibility.py",
         "requirements-eventnet.txt", "requirements-mobile.txt")


def tracked_text_hash(data):
    """Match the repository's LF blobs even on a Windows CRLF checkout."""
    return ds.sha256(data.replace(b"\r\n", b"\n"))


class MotionForecast(nn.Module):
    def __init__(self, histories):
        super().__init__()
        self.register_buffer("mean", histories.mean(dim=(0, 2), keepdim=True))
        self.register_buffer("scale", histories.std(dim=(0, 2), unbiased=False, keepdim=True))
        ds.require(bool((self.scale > 0).all()), "constant motion axis")
        width = CONFIG["width"]
        self.project = nn.Conv1d(6, width, 1)
        self.blocks = nn.Sequential(*(CausalBlock(width, d) for d in CONFIG["dilations"]))
        self.forecast = nn.Linear(width, 6)

    def forward(self, features):
        projected = F.relu(self.project((features - self.mean) / self.scale))
        return self.forecast(self.blocks(projected)[:, :, -1])


def fit(histories, targets):
    torch.set_num_threads(CONFIG["threads"])
    torch.use_deterministic_algorithms(True)
    torch.manual_seed(CONFIG["seed"])
    x, y = torch.from_numpy(histories), torch.from_numpy(targets)
    ds.require(x.shape == (len(x), 6, sources.HISTORY) and y.shape == (len(x), 6) and
               0 < len(x) <= 3600 and x.dtype == y.dtype == torch.float32 and
               torch.isfinite(x).all() and torch.isfinite(y).all(), "invalid development inputs")
    model = MotionForecast(x)
    mean, scale = model.mean[:, :, 0], model.scale[:, :, 0]
    expected = (y - mean) / scale
    persistence = (x[:, :, -sources.FUTURE:].mean(dim=2) - mean) / scale
    optimizer = torch.optim.Adam(model.parameters(), lr=CONFIG["learning_rate"])
    with torch.no_grad():
        metrics = {"persistence": F.mse_loss(persistence, expected).item(),
                   "initial": F.mse_loss(model(x), expected).item()}
    for _ in range(CONFIG["full_batch_steps"]):
        optimizer.zero_grad(set_to_none=True)
        loss = F.mse_loss(model(x), expected)
        ds.require(torch.isfinite(loss), "nonfinite loss")
        loss.backward()
        optimizer.step()
    with torch.no_grad():
        metrics["final"] = F.mse_loss(model.eval()(x), expected).item()
    ds.require(all(np.isfinite(v) for v in metrics.values()), "invalid development MSE")
    return model, metrics


class DevelopmentReader(mobile.CalibrationDataReader):
    def __init__(self, histories):
        self.rows = iter(histories)

    def get_next(self):
        row = next(self.rows, None)
        return None if row is None else {"features": np.ascontiguousarray(row[None])}


def export(model, histories, destination):
    fp32 = destination / "forecast-fp32.onnx"
    int8 = destination / "forecast-int8.onnx"
    torch.onnx.export(model, torch.zeros(1, 6, sources.HISTORY), str(fp32),
                      dynamo=True, opset_version=18, input_names=["features"],
                      output_names=["forecast"], external_data=False, verbose=False)
    # PyTorch attaches absolute paths and source lines to nodes. Remove them
    # before quantization so neither graph depends on the checkout location.
    exported = onnx.load(str(fp32), load_external_data=False)
    for node in exported.graph.node:
        for index in reversed(range(len(node.metadata_props))):
            if node.metadata_props[index].key == "pkg.torch.onnx.stack_trace":
                del node.metadata_props[index]
    onnx.save(exported, str(fp32))
    onnx.checker.check_model(str(fp32))
    prepared = destination / "prepared.onnx"
    mobile.quant_pre_process(str(fp32), str(prepared), skip_optimization=True)
    mobile.quantize_static(
        str(prepared), str(int8), DevelopmentReader(histories),
        quant_format=mobile.QuantFormat.QDQ, per_channel=True,
        activation_type=mobile.QuantType.QInt8, weight_type=mobile.QuantType.QInt8,
        calibrate_method=mobile.CalibrationMethod.MinMax,
        extra_options={"ActivationSymmetric": True, "WeightSymmetric": True},
    )
    prepared.unlink()
    onnx.checker.check_model(str(int8))
    graph = onnx.load(str(int8), load_external_data=False).graph
    ds.require(any(t.data_type == onnx.TensorProto.INT8 for t in graph.initializer) and
               any(n.op_type == "DequantizeLinear" for n in graph.node), "missing int8 QDQ")
    results = {}
    with torch.no_grad():
        reference = np.stack([model(torch.from_numpy(row[None])).numpy()[0] for row in histories])
    for path in (fp32, int8):
        data = path.read_bytes()
        ds.require(b"pkg.torch.onnx.stack_trace" not in data and str(ds.ROOT).encode() not in data,
                   "local source paths in export")
        session = mobile.session(path)
        ds.require(session.get_inputs()[0].shape == [1, 6, sources.HISTORY], "unexpected input")
        errors = []
        for row, expected in zip(histories, reference):
            inputs = {"features": np.ascontiguousarray(row[None])}
            output = session.run(["forecast"], inputs)[0]
            ds.require(output.shape == (1, 6) and np.isfinite(output).all(), "invalid forecast")
            errors.append(np.max(np.abs(output[0] - expected)))
        results[path.name] = {"bytes": len(data), "sha256": ds.sha256(data),
                              "max_abs_error_vs_torch": float(np.max(errors))}
    return results


def run(root, run_name):
    ds.require(re.fullmatch(r"[a-z0-9][a-z0-9-]{0,47}", run_name), "invalid run name")
    ds.require(torch.__version__ == "2.15.0+cpu" and mobile.ort.__version__ == mobile.RUNTIME_VERSION,
               "use the pinned CPU and export environments")
    ds.require(not any(p.is_symlink() or p.is_junction() for p in (OUTPUT_ROOT, *OUTPUT_ROOT.parents)),
               "checkpoint ancestors cannot be links")
    target = OUTPUT_ROOT / f"{sources.VERSION}-{run_name}"
    ds.require(not target.exists() and not target.is_symlink(), "run already exists")
    x, y, audit, profile = sources.load_pilot(root)
    model, mse = fit(x, y)
    checkpoint = ds.canonical_json({
        "model_version": sources.VERSION, "config": CONFIG,
        "state": {k: v.tolist() for k, v in model.state_dict().items()},
    })
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".forecast-", dir=OUTPUT_ROOT) as temp:
        staging = Path(temp) / "result"
        staging.mkdir()
        (staging / "checkpoint.json").write_bytes(checkpoint)
        report = {
            "model_version": sources.VERSION, "model_status": "experiment", "production_eligible": False,
            "config": CONFIG, "input_manifest_sha256": tracked_text_hash(profile),
            "tracked_text_line_endings": "LF",
            "source_files_sha256": {f: tracked_text_hash(Path(__file__).with_name(f).read_bytes()) for f in FILES},
            "runtime": {"python": platform.python_version(), "os": platform.system(),
                        "torch": torch.__version__, "numpy": np.__version__, "onnx": onnx.__version__,
                        "onnxruntime": mobile.ort.__version__, "device": "cpu", "deterministic": True},
            "audit": audit, "training_sources": ["InterestingITS"], "holdout_windows": 0,
            "checkpoint_sha256": ds.sha256(checkpoint), "parameters": sum(p.numel() for p in model.parameters()),
            "development_standardized_mse": mse, "development_export": export(model, x, staging),
            "acceptance": {"eligible": False, "event_classifier": False, "reviewed_intervals": 0,
                           "heldout_macro_f1": None, "probability_drift": None, "calibration": None,
                           "false_severe_per_hour": None, "native_parity": None, "device_benchmark": None},
        }
        (staging / "report.json").write_bytes(ds.canonical_json(report))
        staging.rename(target)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--run-name", required=True)
    args = parser.parse_args()
    try:
        report = run(args.root, args.run_name)
    except (ValueError, OSError, KeyError, RuntimeError) as exc:
        parser.exit(1, f"pilot failed ({type(exc).__name__}), check the pinned inputs and environment\n")
    print(ds.canonical_json(report).decode("ascii"), end="")


if __name__ == "__main__":
    main()
