"""Pinned offline development inputs for the EventNet v2 pilot."""

import csv
import io
import json
import math
from pathlib import Path
import re

import numpy as np

from .qualify_eventnet_sources import pinned_bytes, require
from .stream_feasibility import HOP, MAX_GAP, STEP, WINDOW

VERSION = "eventnet-v2-pilot-01"
PROFILE = Path(__file__).with_name("experiments") / f"{VERSION}.json"
HISTORY = WINDOW // STEP
FUTURE = 10
SENSORS = ("TotalAcceleration", "Gyroscope")
Q_SIGNALS = ("imu_SMC.csv", "IMU_data.csv", "brkpedal_status.csv", "wheelSpeed.csv")


def audit_baton(split, route_bytes):
    """Check both directions of the publisher's route-to-driver assignment."""
    require(split["split_type"] == "cross_driver", "split_type")
    routes = {}
    reader = csv.DictReader(io.StringIO(route_bytes.decode("utf-8-sig"), newline=""))
    for row in reader:
        key = row["route_id"]
        require(key and key not in routes and row["driver_id"], "route_identity")
        require(row["has_imu"] in ("0", "1"), "route_imu")
        routes[key] = row
    seen_drivers, seen_routes = set(), set()
    training_categories = {}
    summary = {}
    for role in ("train", "val", "test"):
        drivers = set(split[role])
        keys = set(split[role + "_routes"])
        require(drivers and len(drivers) == len(split[role]), "driver_duplicate")
        require(keys and len(keys) == len(split[role + "_routes"]), "route_duplicate")
        require(drivers.isdisjoint(seen_drivers) and keys.isdisjoint(seen_routes), "split_overlap")
        require(keys <= routes.keys(), "unknown_route")
        require({routes[k]["driver_id"] for k in keys} == drivers, "driver_mismatch")
        seen_drivers.update(drivers)
        seen_routes.update(keys)
        rows = [routes[k] for k in sorted(keys)]
        durations = [float(row["duration_sec"]) for row in rows]
        require(all(math.isfinite(d) and d > 0 for d in durations), "route_duration")
        summary[role] = {
            "drivers": len(drivers),
            "routes": len(keys),
            "imu_listed": sum(row["has_imu"] == "1" for row in rows),
            "listed_seconds": math.fsum(durations),
        }
        for field in ("vehicle_model", "device_type"):
            values = [row[field].strip().casefold() for row in rows]
            known = set(values) - {"", "unknown"}
            if role == "train":
                training_categories[field] = known
            summary[role][field] = {
                "known_categories": len(known),
                "unknown_routes": sum(v not in known for v in values),
                "categories_shared_with_train": (
                    None if role == "train" else len(known & training_categories[field])
                ),
            }
    require(seen_routes == routes.keys(), "incomplete_split")
    return summary


def audit_qbrake(folders, inventory):
    """Count co-listed instruments without assuming synchronization or truth."""
    require(len({row["id"] for row in folders}) == len(folders), "duplicate_folder")
    roots = {row["name"]: row["id"] for row in folders if row["parent_id"] is None}
    require(len(roots) == sum(row["parent_id"] is None for row in folders), "duplicate_root")
    sessions = {}
    for branch in ("original_data", "processed_data"):
        names = [row["name"] for row in folders if row["parent_id"] == roots[branch]]
        require(names and len(set(names)) == len(names), "duplicate_session")
        sessions[branch] = set(names)
    require(sessions["original_data"] == sessions["processed_data"], "session_mismatch")
    signals = {name: set() for name in sessions["original_data"]}
    digests = set()
    for row in inventory:
        session, signal = row["session"], row["signal"]
        require(session in signals and signal in Q_SIGNALS, "unknown_instrument")
        require(signal not in signals[session], "duplicate_instrument")
        require(type(row["bytes"]) is int and row["bytes"] > 0, "empty_instrument")
        digest = row["sha256"]
        require(re.fullmatch("[a-f0-9]{64}", digest) and digest not in digests, "instrument_hash")
        digests.add(digest)
        signals[session].add(signal)
    return {
        "sessions": len(signals),
        "sessions_by_signal": {key: sum(key in s for s in signals.values()) for key in Q_SIGNALS},
        "all_four_listed": sum(len(s) == len(Q_SIGNALS) for s in signals.values()),
        "phone_only": sum(s == {Q_SIGNALS[0]} for s in signals.values()),
        "vehicle_without_phone": sum(s == set(Q_SIGNALS[1:]) for s in signals.values()),
    }


def read_prefix(data):
    # A byte-range end can bisect a number. Parse through the last complete newline.
    stop = data.rfind(b"\n")
    require(stop > 0, "empty_prefix")
    reader = csv.reader(io.StringIO(data[:stop].decode("ascii")), strict=True)
    require(next(reader) == ["time", "seconds_elapsed", "y", "z", "x"], "column_order")
    times, elapsed, axes = [], [], []
    for row in reader:
        require(len(row) == 5 and all(0 < len(v) <= 32 for v in row), "stream_row")
        stamp = int(row[0])
        require(0 <= stamp < 2**63 and (not times or stamp > times[-1]), "time_order")
        times.append(stamp)
        elapsed.append(float(row[1]))
        axes.append((float(row[4]), float(row[2]), float(row[3])))
    require(len(times) >= 2, "short_stream")
    time = np.array(times, dtype=np.int64)
    seconds = np.array(elapsed)
    values = np.array(axes)
    require(np.isfinite(values).all() and np.abs(values).max() <= 1e6, "invalid_axis")
    require(np.isfinite(seconds).all() and np.all(np.diff(seconds) > 0), "elapsed_order")
    return time, seconds, values


def align(stream, grid, origin, elapsed_origin):
    times, seconds, axes = stream
    relative = times - origin
    residual = np.abs(relative - (seconds - elapsed_origin) * 1e9)
    require(residual.max() <= 1_000, "clock_disagreement")
    upper = np.searchsorted(relative, grid)
    lower = upper - (relative[upper] != grid)
    bracket = relative[upper] - relative[lower]
    delay = relative[upper] - grid
    fraction = (grid - relative[lower]) / np.maximum(1, bracket)
    samples = axes[lower] + fraction[:, None] * (axes[upper] - axes[lower])
    return samples, bracket <= MAX_GAP, delay, {
        "rows": len(times),
        "max_gap_ns": int(np.diff(times).max()),
        "max_elapsed_disagreement_ns": float(residual.max()),
        "interpolated_targets": int(np.count_nonzero(bracket)),
        "unsupported_targets": int(np.count_nonzero(bracket > MAX_GAP)),
    }


def forecast_windows(accel, gyro):
    """Keep source axes and reject histories looking ahead to the first forecast tick."""
    origin = max(accel[0][0], gyro[0][0])
    end = min(accel[0][-1], gyro[0][-1])
    require(WINDOW + FUTURE * STEP <= end - origin <= 3_600_000_000_000, "overlap")
    grid = np.arange(STEP, end - origin + 1, STEP, dtype=np.int64)
    elapsed_origin = accel[1][0] + (origin - accel[0][0]) / 1e9
    streams = [align(s, grid, origin, elapsed_origin) for s in (accel, gyro)]
    samples = np.column_stack([s[0] for s in streams]).astype(np.float32)
    supported = streams[0][1] & streams[1][1]
    delay = np.maximum(streams[0][2], streams[1][2])
    histories, targets = [], []
    starts = range(0, len(grid) - HISTORY - FUTURE + 1, HOP // STEP)
    for start in starts:
        cut = start + HISTORY
        if not supported[start:cut + FUTURE].all() or delay[cut - 1] >= STEP:
            continue
        histories.append(samples[start:cut].T)
        targets.append(samples[cut:cut + FUTURE].mean(axis=0))
    require(histories, "no_supported_history")
    summary = {key: stream[3] for key, stream in zip(SENSORS, streams)}
    summary.update({
        "overlap_ns": int(end - origin),
        "candidate_windows": len(starts),
        "development_windows": len(histories),
        "max_supported_lookahead_ns": int(delay[supported].max()),
        "native_quality_verified": False,
    })
    return np.stack(histories), np.stack(targets), summary


def load_pilot(root: Path):
    profile_bytes = PROFILE.read_bytes()
    profile = json.loads(profile_bytes)
    require(profile["version"] == VERSION, "profile_version")

    def read(name):
        return pinned_bytes(root / name, profile["inputs"][name])

    baton = audit_baton(json.loads(read("baton-split.json")), read("baton-routes.csv"))
    qbrake = audit_qbrake(json.loads(read("qbrake-folders.json")), json.loads(read("qbrake-sensors.json")))
    x, y, phone = forecast_windows(*(read_prefix(read(f"interesting-{s}.csv.prefix")) for s in SENSORS))
    return x, y, {"BATON": baton, "Q-Brake": qbrake, "InterestingITS": phone}, profile_bytes
