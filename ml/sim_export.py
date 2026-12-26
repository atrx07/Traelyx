"""Two prespecified synthetic-only ONNX exports and benchmark fixtures."""
from pathlib import Path
import json

import numpy as np
import onnx
from onnx import helper, numpy_helper
import torch

from . import datasets as ds, mobile_export as mobile, sim_model
from .sim_motion import CLASSES, VERSION

STATIC = "static_s8s8"
WEIGHTS = "weight_only_s8"
VARIANTS = (STATIC, WEIGHTS)
OPERATORS = ("Conv", "Gemm", "MatMul")


class Reader(mobile.CalibrationDataReader):
    def __init__(self, inputs):
        self.rows = iter(inputs)

    def get_next(self):
        row = next(self.rows, None)
        return None if row is None else {"features": np.ascontiguousarray(row[None])}


def weight_only(source, target):
    """Quantize only learned kernels. Dequantize to float for execution."""
    model = onnx.load(str(source), load_external_data=False)
    graph = model.graph
    weights = {p.name: p for p in graph.initializer}
    nodes = []
    for node in graph.node:
        if node.op_type not in OPERATORS:
            continue
        original = weights[node.input[1]]
        w = numpy_helper.to_array(original)
        transpose = next((a.i for a in node.attribute if a.name == "transB"), 0)
        axis = 0 if node.op_type == "Conv" or transpose else 1
        axes = tuple(i for i in range(w.ndim) if i != axis)
        scale = np.maximum(np.max(np.abs(w), axis=axes, keepdims=True) / 127, np.finfo(np.float32).tiny)
        quantized = np.rint(w / scale).clip(-127, 127).astype(np.int8)
        name = original.name
        graph.initializer.remove(original)
        inputs = []
        for suffix, value in (("_s8", quantized), ("_scale", scale.reshape(-1)),
                              ("_zero", np.zeros(w.shape[axis], np.int8))):
            inputs.append(name + suffix)
            graph.initializer.append(numpy_helper.from_array(value, inputs[-1]))
        nodes.append(helper.make_node("DequantizeLinear", inputs, [name], axis=axis))
    ds.require(len(nodes) == 5, "expected four convolutions and one classifier")
    for node in reversed(nodes):
        graph.node.insert(0, node)
    onnx.save(model, str(target))


def export(root: Path, model, train):
    fp = root / mobile.MODEL_FILES["fp32"]
    paths = {"fp32": fp, **{k: root / f"{k}.onnx" for k in VARIANTS}}
    torch.onnx.export(model, torch.zeros(1, 4, 600), str(fp), dynamo=True, opset_version=18,
                      input_names=["features"], output_names=["logits"], external_data=False, verbose=False)
    graph = onnx.load(str(fp), load_external_data=False)
    for node in graph.graph.node:
        # The exporter stores absolute source paths in per-node metadata.
        del node.metadata_props[:]
    onnx.save(graph, str(fp))
    prepared = root / "prepared.onnx"
    # Fixed dimensions. Standard ONNX inference handles pooled concatenation.
    mobile.quant_pre_process(str(fp), str(prepared), skip_optimization=True, skip_symbolic_shape=True)
    mobile.quantize_static(str(prepared), str(paths[STATIC]), Reader(train),
                           op_types_to_quantize=list(OPERATORS), quant_format=mobile.QuantFormat.QDQ,
                           per_channel=True, activation_type=mobile.QuantType.QInt8,
                           weight_type=mobile.QuantType.QInt8, calibrate_method=mobile.CalibrationMethod.MinMax,
                           extra_options={"ActivationSymmetric": True, "WeightSymmetric": True})
    prepared.unlink()
    weight_only(fp, paths[WEIGHTS])
    for kind, path in paths.items():
        onnx.checker.check_model(str(path), full_check=True)
        data = path.read_bytes()
        ds.require(len(data) <= 1_000_000 and str(ds.ROOT).encode() not in data and b"stack_trace" not in data,
                   "unexpected graph size or paths")
        if kind != "fp32":
            g = onnx.load(str(path), load_external_data=False).graph
            kernels = [t for t in g.initializer if t.data_type == onnx.TensorProto.INT8 and len(t.dims) >= 2]
            ds.require(len(kernels) == 5 and any(n.op_type == "DequantizeLinear" for n in g.node)
                       and any(n.op_type == "QuantizeLinear" for n in g.node) == (kind == STATIC),
                       "incorrect quantization form")
    return paths


def fixture_inputs():
    """Eight sparse numerical probes, small enough for the existing bounded JSON reader."""
    x = np.zeros((8, 4, 600), dtype=np.float32)
    x[1, 0, 195:305] = 3
    x[2, 0, 255:405] = -3
    for i, sign in ((3, 1), (4, -1)):
        x[i, 1, 215:365] = sign*2
        x[i, 3, 215:365] = sign*.25
    x[5, 2, 290:310] = 4
    x[6, 0, ::7] = .5
    x[6, 2, 1::3] = -1
    x[7, 0, 130:230] = -2
    x[7, 3, 100:185] = -.125
    return x


def write_fixtures(root, sessions, selected, temperature, passed):
    x = fixture_inputs()
    cases = [{"name": f"sim-{i}", "features_nct": [int(v) if v.is_integer() else v for v in row.ravel().tolist()],
              "references": {}} for i, row in enumerate(x)]
    metadata = {}
    for kind, name in mobile.MODEL_FILES.items():
        session = sessions["fp32" if kind == "fp32" else selected]
        for case, logits in zip(cases, sim_model.ort_logits(session, x)):
            case["references"][kind] = logits.tolist()
        data = (root / name).read_bytes()
        metadata[kind] = {"file": name, "bytes": len(data), "sha256": ds.sha256(data)}
    fixture = {"version": VERSION, "shape": [1, 4, 600], "classes": CLASSES,
               "fixture_origin": "generated_not_sensors_or_recorded_tasks", "production_eligible": False,
               "temperature": temperature, "quantized_numerical_gate_pass": passed, "quantization": selected,
               "gates": mobile.GATES, "cases": cases, "models": metadata}
    data = json.dumps(fixture, sort_keys=True, allow_nan=False, separators=(",", ":")).encode("ascii")
    ds.require(len(data) <= 100_000, "oversize mobile fixtures")
    (root / "fixtures.json").write_bytes(data)
    return {"models": metadata, "fixtures_sha256": ds.sha256(data)}
