# EventNet v2 on a second public recording

**Decision, 2026-12-24.** Keep pilot 01 retired. On one previously inspected
Zenodo drive, the frozen neural forecasts had about twice the mean squared
error of repeating the last 100 ms. Their errors tended to be larger in
maneuvers, but measuring motion directly ranked the intervals at least as
well. This experiment gives no reason to promote the model or select a
detection threshold. M7.4 stays open.

[Fixed protocol](../exec-plans/active/M7_EVENTNET_ACCEPTANCE_FOLLOWUP.md) ·
[Pilot 01](EVENTNET_V2_PILOT_01.md) ·
[Aggregate results and hashes](eventnet-v2-transfer-01-result.json)

## What was measured

The frozen InterestingITS models predict the next 100 ms mean of each of
six standardized motion channels. The diagnostic produced **5,807 forecasts**
from one driver. Six-second histories overlap. No samples bridged a prediction
boundary within a forecast. These counts measure computations on a single
recording, with no independent driver evaluation.

| Method | Standardized forecast MSE, lower is better | Maneuver ranked higher, out of 124 pairs |
| --- | ---: | ---: |
| Repeat the previous 100 ms | **0.27694** | 61 (49.2%) |
| Frozen float32 | 0.56613 | 99 (79.8%) |
| Frozen int8 | 0.56559 | 99 (79.8%) |
| Direct motion strength | Outside the forecasting task | 100 (80.6%) |

The largest absolute int8 versus float32 difference was 1.03587 in
standardized forecast units. The v1 probability threshold does not apply.
There was no new fit, quantization calibration, checkpoint selection or
adjustment of any acceptance gate.

**Reading the pair counts.** For the first three rows the measure was
squared forecast error averaged over the six axes. The fourth used the
mean of the squares of the six standardized target means. All four measures
require observing the target. We averaged each measure within each eligible
annotation and compared every maneuver against each non-aggressive interval.
There were 31 maneuvers and just four comparison intervals, giving 124
dependent pairs and zero ties. A difference of one pair offers little
evidence of an advantage. These fractions are descriptive rankings only.
They cannot be interpreted as event accuracy, recall or detection latency.

Of 38 publisher annotations, 35 contained at least one complete forecast
target after warm-up and history requirements. That accounted for 1,431
targets. The other 4,376 targets contributed to forecast error only.
We assigned them no class. The four comparison intervals do not establish
reviewed ordinary driving hours. No severity, false severe events per hour,
probability calibration, native parity or physical-device performance
was measured.

## Scope and reproducibility

Use the [existing source review](EVENTNET_FEATURE_FEASIBILITY_V1.md) for the
clock convention, attribution and sensor limits. The source is Escottá and
Beccaro (2022), [Driving Events Dataset v1](https://doi.org/10.5281/zenodo.6570972),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), trip 2. We reused
only the two measured motion streams and their annotation file. The original
qualification run has no predictions. This separate diagnostic uses the
[InterestingITS](https://huggingface.co/datasets/InterestingITS/smartphone_in_vehicle_multisensor)
graphs from pilot 01, with the original training and input hashes intact.
No endorsement is implied.

We retained each phone's file axes. At 100 Hz, the first 6,000 ticks alone
determine channel means and population standard deviations. After a 100 ms
gap, the first prediction needs 600 history ticks. For each later forecast
we map standardized histories to the frozen model's original input scale.
This arithmetic leaves the mismatch between linear and total acceleration,
unknown mount alignment and sensor quality unresolved. The publisher's
audio-derived annotations have unverified clock alignment. We counted a
target only when its time span and raw interpolation brackets fit inside one
annotation. History can contain earlier context. Labels entered the analysis
after all predictions.

Using the [isolated mobile environment](../../ml/README.md), point
`--pilot-dir` at an exact local copy of the pinned checkpoint and both ONNX
files. The runner checks their hashes as well as the input digests, then
prints aggregates. It reads no other drives and makes no network requests.

```sh
python -m ml.eventnet_v2_transfer --root .dart_tool/m7-stream-feasibility --pilot-dir ml/checkpoints/eventnet-v2-pilot-01-final-a
python -W error::ResourceWarning -m unittest tests.tool.test_eventnet_v2_transfer
```

Two host processes using the separate matching pilot exports reproduced the
same report bytes. A second calculation using NumPy interpolation and direct
pair enumeration verified support boundaries, forecast losses and rankings.
CI uses generated observations only. No private traces or model files are
published.

## Next evidence needed

Both BATON repositories still showed manual access. Q-Brake's README,
acquisition protocol and sensor description returned HTTP 403 on this host.
No new source access resulted. For the next classifier experiment prioritize
permission, matched measurements and independently reviewed event and
ordinary intervals from separate drivers. Keep this trip and the original
pilot journey out of any locked evaluation. See the
[evidence protocol](EVENTNET_EVIDENCE_COLLECTION_V1.md).
