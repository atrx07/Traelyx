# M7.4 synthetic motion and Android inference

**2026-12-26 · Experiment only.** The generated six-class classifier is
reproducible. The export with per-channel int8 **weight storage** and floating
point operations passed the synthetic numerical checks, three x86_64
emulator trials and three physical ARM64 trials. Static signed int8 weight and activation quantization
failed. Neither graph is approved for use in the app. M7.4 remains open.

[Plan](../exec-plans/active/M7_EVENTNET_ACCEPTANCE_FOLLOWUP.md) ·
[Host report](eventnet-sim-v1-result.json) ·
[Packages and emulator](eventnet-sim-v1-android.json) ·
[Physical ARM64 measurements](eventnet-sim-v1-arm64.json) ·
[Existing numerical limits](EVENTNET_MOBILE_V1.md)

## What the comparison measures

Each test condition uses the same 240 underlying examples, 40 per class.
The four rows are paired variants. Scores measure agreement with the
generator's labels. The comparison rule uses smoothed peaks and has no
connection to Traelyx scoring. Higher macro F1 is better.

| Generated condition | Rule | FP32 | Int8 weights | Worst probability difference from FP32 | Changed top class |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nominal | 0.9674 | 0.9876 | 0.9876 | 0.00865 | 0 |
| Added noise | 0.9752 | 0.9835 | 0.9835 | 0.01268 | 0 |
| Incorrect supplied mount | 0.9671 | 0.9958 | 0.9958 | 0.03533 | 0 |
| Combined stress | 0.9381 | 0.9709 | 0.9750 | 0.02916 | 1 |

The single changed prediction under combined stress accounts for the small
F1 increase. With only 40 examples per class, the differences between rows
cannot establish how noise or mounting errors affect real drivers. The host
report includes class order, confusion matrices (true rows, predicted
columns), per-class precision, recall and F1, background errors, negative
log likelihood, multiclass Brier score and ten-bin top-confidence ECE.

## Fixed design

- `eventnet-sim-v1` generates all data from seed 742401. No downloads, saved
  trips, private examples, pretraining or external labels enter the run.
  Groups 0–15 train (576 windows), 20–23 calibrate (120), 30–33 select the
  quantization scheme (120), 40–47 supply the final comparisons. Each group
  has a separately generated mounting basis, vibration frequency, gains and
  biases. The groups share a generator and do not represent independent drivers.
- Each six-second example has background motion or one idealized pulse for
  acceleration, braking, a left or right turn, or a bump. Turns couple speed,
  yaw and lateral acceleration. The simulator adds gravity, device rotation,
  drift, vibration, noise and separate clock jitter to acceleration and gyro.
  Extra noise multiplies the injected sensor noise by 3.8. Mount error adds
  a signed yaw, pitch and roll offset of 12°, 2° and −2°. Combined stress
  adds both, three missing ticks per stream and a different motion envelope.
- The simulator inverts a supplied fixed proper rotation, subtracts simulated
  gravity and samples forward, left, up (m/s²) and yaw (rad/s) in float32
  NCT `[1,4,600]` at 100 Hz. Unit tests verify known quarter turns and
  tilt, missing, unstable or reflected mounts, clock defects, nonfinite
  observations and the 50/60 ms bracket boundary. The generator supplies the
  basis and stability flag. A plausible but stale basis can still be wrong.
  Recorded interpolation counts and maximum lookahead describe this
  simulator. Native sensor accuracy, filtering history and the
  [M3 quality contract](EVENTNET_INPUT_QUALITY_V2.md) remain unverified.
- A 742-parameter temporal convolutional network uses training-only channel
  statistics, five-tick average pooling, width eight, causal residual blocks
  at dilations 1, 4 and 16 and mean/max readout. Adam, 24 epochs, batch 48,
  learning rate 0.01, one deterministic CPU thread. One scalar temperature
  selected by calibration NLL on a fixed log grid from 0.1 to 100 changed
  NLL on that same calibration split from 0.06294 to 0.05717 at T=1.38038.
- The quantization choice precedes generation of the final examples. Static
  signed int8 ONNX QDQ uses training-only MinMax activation ranges and
  per-output-channel kernels. It missed the 0.05 drift limit on all three
  pre-test partitions, reaching 0.20844 on selection. The prespecified
  alternative stores all five learned kernels in signed int8 and dequantizes
  them for float computation. It passed all pre-test checks. Both graphs
  remain identifiable by hash. No final-set tuning or v1 retest occurred.
- Across all partitions the largest FP32 versus PyTorch logit error was
  below 0.000031 (limit 0.0001). The selected graph's maximum probability
  difference was 0.03533 (limit 0.05), with no positive macro F1 loss
  (limit 0.02). It used 8,456 bytes versus 9,382 for FP32 and 14,244
  for static QDQ. These are serialized sizes, not runtime memory estimates.

## Isolated Android measurement

A fresh Android API 37 x86_64 emulator ran the self-targeting benchmark in
three fresh instrumentation processes. The package verifier checked exact
native libraries, model hashes, eight fixed input probes, no permissions,
no providers or app entry points, backup disabled and no cleartext. Runtime
telemetry was disabled before initialization. The benchmark package was
uninstalled, absence verified and the emulator stopped. Both synthetic
packages and the legacy ARM64 package passed packaging and lint checks.
The instrumentation app retains its missing application icon warning.

| Median across three runs | FP32 | Int8 weights |
| --- | ---: | ---: |
| Session creation (ms) | 12.157 | 1.554 |
| Warm median (ms) | 0.02067 | 0.02852 |
| Warm p95 (ms) | 0.04458 | 0.04501 |
| Thread CPU time per inference (µs) | 26.67 | 31.13 |
| Process PSS snapshot (KiB) | 70,812 | 81,049 |

Both graphs reproduced their own host outputs on all eight generated
probes in every run (observed max logit and probability differences both
zero). This checks host-to-Android runtime parity. The two graphs have
different outputs on some windows. FP32 ran first each time. Initialization
and memory snapshots include order, cache and runtime effects. After 200
warmups, each variant ran 10,000 times on one reused input. Timing covers
Java/JNI inference, output extraction and cleanup. No recorder, sensor or
battery workload was included. The 926-byte storage saving did not produce
a speed advantage on the emulator.

### Physical ARM64 follow-up

The authorized TECNO LH8n (API 34) ran the verified ARM64 APK on generated
inputs only. All three trials passed the same parity limits. Across both
graphs and all eight probes, maximum absolute logit error was 0.00000763
and probability error was below 0.000000019 against each graph's own host
references. The benchmark was absent before the run, its installed APK
digest matched, removal was verified and the core APK snapshot was unchanged.
The phone's sensors, accounts, trip history and scoring were not accessed.

| Median across three physical trials | FP32 | Int8 weights |
| --- | ---: | ---: |
| Session creation (ms) | 11.891 | 3.904 |
| Warm median (ms) | 0.14208 | 0.12931 |
| Warm p95 (ms) | 0.24923 | 0.17415 |
| Thread CPU time per inference (µs) | 162.06 | 133.62 |
| Process PSS snapshot (KiB) | 64,238 | 72,633 |

Runtime initialization took 47–62 ms in the three processes. Warm p95
varied from 0.166 to 0.278 ms for FP32 and 0.165 to 0.258 ms for the
int8-weight variant. The overlapping ranges, fixed order and one device
limit speed comparisons. Each run used USB power. Battery readings remained
at 21% and 34 °C over the brief runs. They cannot establish battery cost.
Both packages include the two benchmark graphs and full runtime. The ARM64
debug APK was 37,366,846 bytes. This is not a measured core app size increase.

## Repeat offline

Use the existing hash-pinned CPU and mobile environment in
[the mobile instructions](EVENTNET_MOBILE_V1.md). In the repository root:

```sh
python -W error::ResourceWarning -m unittest tests.tool.test_sim_experiment
python -m ml.sim_experiment --run-name repeat-a
python -m ml.sim_experiment --run-name repeat-b
```

Use unused run names. Compare all six files under the two ignored
`ml/checkpoints/eventnet-sim-v1-repeat-*` directories. On the measured
Windows host, all six matched byte for byte. The unselected quantized
graph keeps its scheme name. `eventnet-int8.onnx` is the selected graph.
The report and fixture explicitly identify the scheme. Cross-platform byte
identity is unverified. The legacy benchmark still defaults to its original
shape and ARM64 target.

With the pinned AAR and Android SDK in place, build the isolated package.
Select `arm64-v8a` or `x86_64` explicitly and verify that same ABI.

```sh
abi=x86_64
android/gradlew -p ml/android-benchmark -PsyntheticAbi="$abi" \
  -PexportDir="$PWD/ml/checkpoints/eventnet-sim-v1-repeat-a" assembleDebug lintDebug --no-daemon
apk=ml/android-benchmark/build/outputs/apk/debug/TraelyxMlBenchmark-debug.apk
apkanalyzer manifest print "$apk" > .dart_tool/sim-manifest.xml
python -m ml.verify_mobile_apk "$apk" .dart_tool/sim-manifest.xml --synthetic-abi "$abi"
```

For an isolated emulator, follow the [benchmark procedure](EVENTNET_MOBILE_V1.md)
with an explicit emulator serial, a fresh instance and package-absence
checks. Use only generated assets. Compare the fixture and model digests in
each new result with those in its own host report.

## Decision boundary

Keep the simulator for deterministic regression and profiling. Its idealized
single-event windows omit uncontrolled phone movement, mixed maneuvers,
real-world sensor failures and the population frequency of ordinary trips.
No severe-event truth, false severe events per hour, real calibration,
detection latency or sustained battery estimate follows. The next production decision requires the
[reviewed evidence protocol](EVENTNET_EVIDENCE_COLLECTION_V1.md), accepted
native feature semantics and vehicle validation. The historical v1 rejection
and the retired v2 motion forecast remain unchanged.
