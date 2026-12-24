"""Offline transfer diagnostic on a single exposed public trip. No model fitting."""

import argparse
import csv
import io
import json
from pathlib import Path
import tempfile

import numpy as np

from . import datasets as ds
from . import mobile_export as mobile
from . import stream_feasibility as streams
from .eventnet_v2_sources import FUTURE, HISTORY, MAX_GAP, STEP
from .qualify_eventnet_sources import LABELS, ZENODO, label_summary, pinned_bytes, require

VERSION = "eventnet-v2-transfer-01"
WARMUP = 60_000_000_000 // STEP
PILOT_HASH = "e53f38f0239d9a849d9c96b89d1826a6e8d606287b7e247a6f47a79bd5c87f3b"
PROFILE_HASH = "270493500b6f17831e9c72aff6caad3179952915d4e09f3008f109d40218961c"
LABEL_FILE = "Labeled_events_2.csv"
METHODS = ("persistence", "fp32", "int8")
MEASURES = (*METHODS, "target_energy")


def pinned_json(path, digest):
    data = path.read_bytes().replace(b"\r\n", b"\n")
    require(ds.sha256(data) == digest, "reference_changed")
    return json.loads(data)


def read_trip(root):
    profile = pinned_json(streams.PROFILE, PROFILE_HASH)
    pins = {f["name"]: (f["bytes"], f["sha256"]) for f in profile["files"]}
    channels = []
    for name, kind in (("Linear_Acceleration_2.csv", "acceleration"), ("Gyroscope_2.csv", "gyroscope")):
        data = pinned_bytes(root / name, pins[name])
        times, _ = streams.inspect_stream(data, kind)
        axes = np.loadtxt(io.BytesIO(data), delimiter=",", skiprows=1, usecols=(1, 2, 3))
        require(axes.shape == (len(times), 3) and np.isfinite(axes).all(), "axes")
        channels.append((np.asarray(times), axes))
    return channels


def read_labels(root):
    data = pinned_bytes(root / LABEL_FILE, ZENODO[LABEL_FILE])
    label_summary(data)
    rows = csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
    return [(streams.time_nanos(r["start"])[0], streams.time_nanos(r["end"])[0], r["target"])
            for r in rows]


def grid_values(channels):
    """Return a common grid and the outer raw support for every interpolated tick."""
    start = max(t[0] for t, _ in channels)
    end = min(t[-1] for t, _ in channels)
    require((WARMUP + HISTORY + 2 * FUTURE) * STEP <= end - start <= 3600 * 10**9, "span")
    grid = np.arange(start + STEP, end + 1, STEP, dtype=np.int64)
    left, right = grid.copy(), grid.copy()
    columns = []
    for t, axes in channels:
        hi = np.searchsorted(t, grid)
        lo = hi - (t[hi] != grid)
        span = t[hi] - t[lo]
        require(np.all(span <= MAX_GAP), "oversized_bracket")
        weight = (grid - t[lo]) / np.maximum(1, span)
        columns.append(axes[lo] + weight[:, None] * (axes[hi] - axes[lo]))
        left = np.minimum(left, t[lo])
        right = np.maximum(right, t[hi])
    data = np.column_stack(columns)
    prefix = data[:WARMUP]
    scale = prefix.std(axis=0)
    require(np.all(scale > 0) and np.isfinite(data).all(), "invalid_warmup")
    require(right[WARMUP - 1] < left[WARMUP + FUTURE], "warmup_overlap")
    return grid, left, right, (data - prefix.mean(axis=0)) / scale


def compare(channels, mean, scale, sessions):
    grid, left, right, z = grid_values(channels)
    require(mean.shape == scale.shape == (1, 6, 1) and np.all(scale > 0) and
            np.isfinite(mean).all() and np.isfinite(scale).all(), "pilot_normalizer")
    scores, support = [], []
    rejected = 0
    worst = 0.0
    for cut in range(WARMUP + FUTURE + HISTORY, len(grid) - FUTURE + 1, FUTURE):
        if right[cut - 1] >= left[cut]:
            rejected += 1
            continue
        # Re-express dimensionless histories in the frozen normalizer's input scale.
        history = z[cut - HISTORY:cut].T[None]
        features = np.ascontiguousarray(history * scale + mean, dtype=np.float32)
        require(np.isfinite(features).all(), "history_overflow")
        target = z[cut:cut + FUTURE].mean(axis=0)
        estimates = [z[cut - FUTURE:cut].mean(axis=0)]
        for kind in METHODS[1:]:
            output = sessions[kind].run(["forecast"], {"features": features})[0]
            require(output.shape == (1, 6) and np.isfinite(output).all(), "invalid_forecast")
            estimates.append(output[0].astype(np.float64))
        worst = max(worst, float(np.abs(estimates[1] - estimates[2]).max()))
        errors = [np.mean((v - target) ** 2) for v in estimates]
        scores.append([*errors, np.mean(target ** 2)])
        support.append((min(grid[cut - 1], left[cut]), right[cut + FUTURE - 1]))
    require(scores and np.isfinite(scores).all(), "no_valid_forecasts")
    return np.asarray(support), np.asarray(scores), rejected, worst


def interval_summary(support, scores, intervals):
    """Give each observed annotation one vote regardless of duration."""
    means, classes = [], []
    counts = {k: 0 for k in LABELS}
    assigned = 0
    for start, end, label in intervals:
        inside = (support[:, 0] >= start) & (support[:, 1] <= end)
        if inside.any():
            assigned += int(inside.sum())
            counts[label] += 1
            means.append(scores[inside].mean(axis=0))
            classes.append(label)
    n_control = counts["0"]
    n_event = len(means) - n_control
    pairs = n_control * n_event
    rates = {k: None for k in MEASURES}
    if pairs:
        event = np.asarray(classes) != "0"
        values = np.asarray(means)
        for i, key in enumerate(MEASURES):
            delta = values[event, i, None] - values[~event, i]
            rates[key] = float(((delta > 0).sum() + 0.5 * (delta == 0).sum()) / pairs)
    return {
        "publisher_intervals": len(intervals), "covered_intervals": len(means),
        "covered_by_label": {LABELS[k]: v for k, v in counts.items()},
        "fully_contained_targets": assigned, "unassigned_targets": len(scores) - assigned,
        "pairs": pairs, "maneuver_rank_fraction": rates,
    }


def run(root, pilot_dir):
    report = pinned_json(ds.ROOT / "docs/reference/eventnet-v2-pilot-01-result.json", PILOT_HASH)
    require(np.__version__ == report["runtime"]["numpy"] and
            mobile.ort.__version__ == report["runtime"]["onnxruntime"], "runtime_version")
    state = json.loads(pinned_bytes(pilot_dir / "checkpoint.json", (52462, report["checkpoint_sha256"])))["state"]
    channels = read_trip(root)
    with tempfile.TemporaryDirectory(prefix="forecast-replay-") as tmp:
        sessions = {}
        for kind in METHODS[1:]:
            filename = f"forecast-{kind}.onnx"
            pin = report["development_export"][filename]
            # Run only the verified snapshot, even if an input path changes later.
            path = Path(tmp) / filename
            path.write_bytes(pinned_bytes(pilot_dir / filename, (pin["bytes"], pin["sha256"])))
            sessions[kind] = mobile.session(path)
        support, scores, rejected, worst = compare(
            channels, np.asarray(state["mean"]), np.asarray(state["scale"]), sessions)
    return {
        "version": VERSION, "role": "single_driver_exposed_development_only",
        "pilot_report_sha256": PILOT_HASH, "zenodo_profile_sha256": PROFILE_HASH,
        "labels_sha256": ZENODO[LABEL_FILE][1],
        "code_sha256": {p.name: ds.sha256(p.read_bytes().replace(b"\r\n", b"\n")) for p in (
            Path(__file__), Path(streams.__file__), Path(__file__).with_name("qualify_eventnet_sources.py"),
            Path(__file__).with_name("eventnet_v2_sources.py"), Path(mobile.__file__))},
        "runtime": {"onnxruntime": mobile.ort.__version__, "numpy": np.__version__, "device": "cpu"},
        "warmup_ticks": WARMUP, "step_ns": STEP, "history_ticks": HISTORY, "forecast_ticks": FUTURE,
        "forecasts": len(scores), "rejected_shared_support": rejected,
        "standardized_mse": {key: float(scores[:, i].mean()) for i, key in enumerate(METHODS)},
        "int8_max_abs_difference_vs_fp32": worst,
        "publisher_annotations": interval_summary(support, scores, read_labels(root)),
        "acceptance": {"production_eligible": False, "independent_drivers_evaluated": 0,
                       "event_macro_f1": None, "false_severe_per_hour": None, "calibration": None,
                       "probability_drift": None, "native_parity": None, "device_benchmark": None},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--pilot-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = run(args.root, args.pilot_dir)
    except (ValueError, OSError, KeyError, csv.Error, RuntimeError) as exc:
        parser.exit(1, f"Transfer diagnostic failed ({type(exc).__name__}). Check pins and runtime.\n")
    print(ds.canonical_json(result).decode("ascii"), end="")


if __name__ == "__main__":
    main()
