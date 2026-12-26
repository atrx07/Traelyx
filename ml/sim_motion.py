"""Synthetic vehicle motion for an isolated M7.4 diagnostic. No recorded inputs."""
import numpy as np

from .datasets import require

VERSION = "eventnet-sim-v1"
SEED = 742401
CLASSES = ("background", "acceleration", "braking", "left", "right", "bump")
GROUPS = {"train": tuple(range(16)), "calibration": tuple(range(20, 24)),
          "selection": tuple(range(30, 34)), "test": tuple(range(40, 48))}
STRESSES = ("nominal", "noise", "mount_error", "combined")
STEP_NS, MAX_GAP_NS = 10_000_000, 50_000_000
GRID = np.arange(1, 601, dtype=np.int64) * STEP_NS
GRAVITY = np.array([0., 0., 9.80665])


def rotation(yaw, pitch, roll):
    """Active right-handed rotation, radians, about z, y, x in matrix order."""
    a, b, c = np.cos([yaw, pitch, roll])
    d, e, f = np.sin([yaw, pitch, roll])
    return np.array([[a*b, a*e*f-d*c, a*e*c+d*f],
                     [d*b, d*e*f+a*c, d*e*c-a*f], [-e, b*f, b*c]])


def interpolate(times, axes):
    require(times.ndim == 1 and times.dtype == np.int64 and 2 <= len(times) <= 5000
            and axes.shape == (len(times), 3), "sensor shape or clock")
    require(0 <= times[0] <= GRID[0] and GRID[-1] <= times[-1] <= GRID[-1] + MAX_GAP_NS
            and np.all(np.diff(times) > 0), "clock order or coverage")
    require(np.isfinite(axes).all() and np.max(np.abs(axes)) <= 1000, "invalid sensor values")
    hi = np.searchsorted(times, GRID)
    lo = hi - (times[hi] != GRID)
    span = times[hi] - times[lo]
    require(span.max() <= MAX_GAP_NS, "unsupported bracket")
    fraction = (GRID - times[lo]) / np.maximum(span, 1)
    values = axes[lo] + fraction[:, None] * (axes[hi] - axes[lo])
    return values, {"interpolated": int(np.count_nonzero(span)), "max_bracket_ns": int(span.max()),
                    "max_lookahead_ns": int((times[hi] - GRID).max())}


def extract(acceleration, gyroscope, vehicle_to_phone, *, stable):
    """Numerical simulator only. No native quality or inferred orientation."""
    r = vehicle_to_phone
    require(stable is True and isinstance(r, np.ndarray) and r.shape == (3, 3)
            and np.isfinite(r).all() and np.max(np.abs(r.T @ r - np.eye(3))) < 1e-6
            and abs(np.linalg.det(r) - 1.) < 1e-6, "untrusted mount")
    a, a_quality = interpolate(*acceleration)
    g, g_quality = interpolate(*gyroscope)
    # Inputs are row vectors. Right multiplication by R undoes sensor = vehicle @ R.T.
    channels = np.column_stack((a @ r - GRAVITY, (g @ r)[:, 2]))
    return np.ascontiguousarray(channels.T, dtype=np.float32), (a_quality, g_quality)


def _clock(rng, drop):
    t = np.arange(601, dtype=np.int64) * STEP_NS
    t[1:-1] += rng.integers(-2_000_000, 2_000_001, size=599)
    if drop:
        start = int(rng.integers(120, 480))
        t = np.delete(t, np.arange(start, start + 3))
    return t


def simulate(group, label, repeat, condition):
    """Same latent maneuver across conditions, independent configuration streams."""
    require(condition in STRESSES and 0 <= label < len(CLASSES), "unknown scenario")
    cfg = np.random.default_rng([SEED, group])
    r = rotation(*cfg.uniform([-np.pi, -.8, -.7], [np.pi, .8, .7]))
    gain = cfg.uniform(.97, 1.03, 6)
    bias = cfg.normal(size=6) * [.09, .09, .09, .007, .007, .007]
    vibration = cfg.uniform(5., 16.)
    rng = np.random.default_rng([SEED, group, label + 1, repeat + 1])
    center, width = rng.uniform(1.35, 4.65), rng.uniform(.28, .92)
    speed, strength = rng.uniform(6., 16.), rng.uniform(1.4, 4.4)
    turn, impact = rng.uniform(.11, .36), rng.uniform(.035, .10)
    road, phase = rng.uniform(.15, .75), rng.uniform(0, 2*np.pi)
    noisy = condition in ("noise", "combined")
    error = condition in ("mount_error", "combined")
    scale = 3.8 if noisy else 1.
    tilt = np.deg2rad([12., 2., -2.]) * (-1 if group % 2 else 1)
    measured = r @ rotation(*tilt) if error else r
    ta = _clock(rng, condition == "combined")
    tg = _clock(rng, condition == "combined")
    clocks = (ta, tg)
    observations = []
    for sensor, clock in enumerate(clocks):
        t = clock / 1e9
        u = (t - center) / width
        pulse = np.exp(-.5*u*u)
        if condition == "combined":
            # Out-of-family envelope with a flatter peak and finite support.
            pulse = np.cos(np.clip(u, -2., 2.) * np.pi / 4) ** 2
        forward = .52 * np.cos(t*1.45 + phase)
        yaw = .035 * np.sin(.95*t + phase)
        up = road * np.sin(2*np.pi*vibration*t + phase)
        if label in (1, 2):
            forward += (1 if label == 1 else -1) * strength * pulse
        elif label in (3, 4):
            yaw += (1 if label == 3 else -1) * turn * pulse
        elif label == 5:
            z = (t-center)/impact
            up += (strength + 1.) * (1-z*z) * np.exp(-.5*z*z)
        if sensor == 0:
            vehicle = np.column_stack((forward, speed*yaw, up)) + GRAVITY
            sigma = np.array([.14, .14, .19])
        else:
            vehicle = np.column_stack((.015*np.sin(2*t), .02*np.cos(3*t), yaw))
            sigma = np.array([.009, .009, .009])
        sl = slice(sensor*3, sensor*3+3)
        raw = (vehicle @ r.T) * gain[sl] + bias[sl] * (1 + .1*t[:, None])
        raw += rng.normal(size=vehicle.shape) * sigma * scale
        observations.append((clock, raw))
    return extract(*observations, measured, stable=True)


def corpus(role, condition=None):
    ids = [g for split in GROUPS.values() for g in split]
    require(len(ids) == len(set(ids)) and role in GROUPS, "invalid group split")
    require((role == "test" and condition in STRESSES) or (role != "test" and condition is None),
            "wrong condition for role")
    features, labels, quality = [], [], []
    repeats = 6 if role == "train" else 5
    for group in GROUPS[role]:
        for label in range(len(CLASSES)):
            for i in range(repeats):
                mode = condition or STRESSES[(group + i) % len(STRESSES)]
                x, q = simulate(group, label, i, mode)
                features.append(x)
                labels.append(label)
                quality.extend(q)
    return np.stack(features), np.array(labels, dtype=np.int64), {
        "interpolated_sensor_ticks": sum(q["interpolated"] for q in quality),
        "max_bracket_ns": max(q["max_bracket_ns"] for q in quality),
        "max_lookahead_ns": max(q["max_lookahead_ns"] for q in quality),
    }


def reference_rule(x):
    """Fixed smoothed peaks for comparison, independent of app scoring."""
    f, _, z, w = x.reshape(len(x), 4, 60, 10).mean(axis=-1).transpose(1, 0, 2)
    scores = np.column_stack((np.ones(len(x)), f.max(1)/1.30, -f.min(1)/1.30,
                              w.max(1)/.1, -w.min(1)/.1, np.abs(z).max(1)/1.45))
    return scores.argmax(axis=1)
