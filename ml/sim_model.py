"""CPU training, calibration and numerical checks for synthetic windows only."""

import numpy as np
import torch
from torch import nn

from . import calibration, datasets as ds, mobile_export as mobile
from .eventnet import CausalBlock
from .sim_motion import CLASSES, SEED, reference_rule

CONFIG = {"width": 8, "dilations": [1, 4, 16], "epochs": 24, "lr": .01, "batch": 48, "seed": SEED}
K = len(CLASSES)


class SimModel(nn.Module):
    def __init__(self, training):
        super().__init__()
        self.register_buffer("mean", training.mean((0, 2), keepdim=True))
        self.register_buffer("scale", training.std((0, 2), keepdim=True, unbiased=False))
        ds.require(bool((self.scale > 0).all()), "constant training channel")
        width = CONFIG["width"]
        self.layers = nn.Sequential(nn.AvgPool1d(5, 5), nn.Conv1d(4, width, 1), nn.ReLU(),
                                    *(CausalBlock(width, d) for d in CONFIG["dilations"]))
        self.classifier = nn.Linear(width*2, K)

    def forward(self, features):
        h = self.layers((features - self.mean) / self.scale)
        return self.classifier(torch.cat((h.mean(2), h.amax(2)), dim=1))


def check(x, y):
    ds.require(x.shape == (len(y), 4, 600) and x.dtype == np.float32 and np.isfinite(x).all()
               and y.shape == (len(x),) and y.dtype == np.int64 and set(y.tolist()) == set(range(K)),
               "expected complete generated split")


def fit(training):
    x, y, _ = training
    check(x, y)
    torch.manual_seed(SEED)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    features, labels = torch.from_numpy(x), torch.from_numpy(y)
    model = SimModel(features)
    optimizer = torch.optim.Adam(model.parameters(), lr=CONFIG["lr"])
    for _ in range(CONFIG["epochs"]):
        for idx in torch.randperm(len(x)).split(CONFIG["batch"]):
            optimizer.zero_grad(set_to_none=True)
            loss = nn.functional.cross_entropy(model(features[idx]), labels[idx])
            ds.require(torch.isfinite(loss), "nonfinite training loss")
            loss.backward()
            optimizer.step()
    return model.eval()


def torch_logits(model, x):
    with torch.inference_mode():
        return model(torch.from_numpy(x)).numpy().astype(np.float64)


def ort_logits(session, x):
    values = np.vstack([session.run(["logits"], {"features": row[None]})[0] for row in x])
    ds.require(values.shape == (len(x), K) and np.isfinite(values).all(), "invalid export result")
    return values.astype(np.float64)


def log_probabilities(logits, temperature):
    ds.require(logits.ndim == 2 and logits.shape[1] == K and np.isfinite(logits).all()
               and .1 <= temperature <= 100, "invalid logits or temperature")
    scores = logits.astype(np.float64) / temperature
    return scores - np.logaddexp.reduce(scores, axis=1, keepdims=True)


def fit_temperature(logits, y):
    """Fixed inverse-temperature search on a separate synthetic calibration split."""
    ds.require(y.shape == (len(logits),) and set(y.tolist()) == set(range(K)), "calibration classes")
    def nll(t):
        return float(-log_probabilities(logits, t)[np.arange(len(y)), y].mean())
    grid = [1.] + np.geomspace(.1, 100., 301).tolist()
    selected = min(grid, key=nll)
    return {"temperature": selected, "nll_before": nll(1.), "nll_after": nll(selected)}


def classification(y, predicted):
    ds.require(predicted.shape == y.shape and np.all((predicted >= 0) & (predicted < K)), "class range")
    cm = np.bincount(y*K + predicted, minlength=K*K).reshape(K, K)
    true = cm.diagonal()
    per_class = 2*true / np.maximum(1, cm.sum(1) + cm.sum(0))
    return {"macro_f1": float(per_class.mean()), "precision": (true / np.maximum(1, cm.sum(0))).tolist(),
            "recall": (true / np.maximum(1, cm.sum(1))).tolist(), "f1": per_class.tolist(),
            "confusion": cm.tolist(), "background_errors": int(cm[0, 1:].sum())}


def metrics(y, logits, t):
    logp = log_probabilities(logits, t)
    p = np.exp(logp)
    prediction = p.argmax(1)
    rel = calibration.reliability(p.max(1).tolist(), (prediction == y).astype(int).tolist())
    return {**classification(y, prediction), "ece_10": rel["ece"],
            "nll": float(-logp[np.arange(len(y)), y].mean()),
            "brier": float(np.square(p - np.eye(K)[y]).sum(1).mean())}


def assess(split, model, sessions, temperature):
    x, y, quality = split
    check(x, y)
    logits = {kind: ort_logits(s, x) for kind, s in sessions.items()}
    fp = logits.pop("fp32")
    reference = torch_logits(model, x)
    result = {"windows": len(y), "sampling": quality, "rule": classification(y, reference_rule(x)),
              "fp32": metrics(y, fp, temperature),
              "fp32_max_logit_error": float(np.max(np.abs(reference - fp)))}
    for kind, q in logits.items():
        difference = np.exp(log_probabilities(fp, temperature)) - np.exp(log_probabilities(q, temperature))
        result[kind] = metrics(y, q, temperature)
        result[kind].update({
            "max_probability_error": float(np.max(np.abs(difference))),
            "macro_f1_loss": result["fp32"]["macro_f1"] - result[kind]["macro_f1"],
            "changed_decisions": int(np.sum(fp.argmax(1) != q.argmax(1))),
        })
    return result


def passes(result, variant):
    limits = mobile.GATES
    return (result["fp32_max_logit_error"] <= limits["fp32_max_logit_error"] and
            result[variant]["max_probability_error"] <= limits["quantized_max_probability_error"] and
            result[variant]["macro_f1_loss"] <= limits["quantized_test_macro_f1_loss"])
