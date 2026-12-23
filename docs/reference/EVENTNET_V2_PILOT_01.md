# EventNet v2 development pilot 01

**2026-12-23 · M7.4 remains open.** The pilot tested motion forecasting,
driver split integrity and braking instrument coverage. Only InterestingITS
supplied training measurements. We have no event classifier, independent
event test or evidence for shipping these weights. The forecast lost to the
simple baseline even on the training slice. Preserve the run and retire this
configuration from consideration for promotion.

See the [fixed plan](../exec-plans/active/M7_EVENTNET_ACCEPTANCE_FOLLOWUP.md),
[input pins](../../ml/experiments/eventnet-v2-pilot-01.json),
[aggregate report](eventnet-v2-pilot-01-result.json) and
[earlier source review](EVENTNET_PUBLIC_SEARCH_2026-12-23.md).

## What the three releases contributed

### InterestingITS — motion forecast

InterestingITS (2026), [Smartphone-in-Vehicle Multisensor Dataset](https://huggingface.co/datasets/InterestingITS/smartphone_in_vehicle_multisensor/blob/a54f2a8da8089ecf9faa53495877ab3413871581/README.md),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Associated study
by [Sun, Yang, Ma and Na (2026)](https://doi.org/10.26599/JICV.2026.9210106).

We selected one development prefix of the Golf expressway recording 1,
Galaxy S10. Reserve the whole journey across all simultaneous devices for
development. Driver identity is unresolved. No sample from this source is
authorized here for an independent evaluation. No coordinates, video, OBD
or reference streams entered the experiment.

The two 8 MiB prefixes held 87,222 complete acceleration rows and 82,353
gyroscope rows. They overlapped for 190.052 s. We discarded the final
incomplete lines, checked strictly increasing nanosecond and elapsed clocks
against one common origin (1 µs tolerance, 274.22 ns maximum discrepancy),
and reordered each source's y/z/x columns to x/y/z. We kept the original
phone frame and source units. No physical scale or vehicle transform was
inferred. Both streams lack the native accuracy and processing history.

We interpolated at 100 Hz inside the overlap, using brackets up to 50 ms.
All 184 six-second windows at one-second spacing had support through their
next 100 ms. Interpolation can use later observations (up to 47.651 ms
across this grid). Reject a history if its last observation reaches the
first future tick. Adjacent interpolants can still share a raw observation.
This offline test establishes neither independent samples nor live latency.

The six-channel input is standardized with development history statistics.
The causal convolutions see the final 127 ticks at readout, despite receiving
600 ticks. The 1,310-parameter model predicts six standardized means over
the next ten ticks. Persistence predicts the means of the preceding ten.
All 20 full-batch updates used the same windows. No tuning or selection
followed the result.

| In-sample standardized mean squared error | Value |
| --- | ---: |
| Before training | 0.446104 |
| After training | 0.143059 |
| Persistence | **0.122436** |

### BATON — driver and route isolation

[Wang et al. (2026)](https://arxiv.org/abs/2604.07263v2),
[OpenLKA benchmark](https://github.com/OpenLKA/BATON/tree/d512acd72b094786a35299cca5f7dd2bbc21f6f1/benchmark_v2),
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
We checked both directions of the driver-to-route assignments and aggregated
only public split and route metadata. All 565 routes list an IMU. Every
driver and route belongs to exactly one partition.

| Publisher partition | Drivers | Routes | Listed hours | Vehicle models shared with training | Device types shared with training |
| --- | ---: | ---: | ---: | ---: | ---: |
| Training | 104 | 405 | 113.81 | — | — |
| Validation | 26 | 84 | 26.45 | 10 of 24 | 3 of 3 |
| Test | 20 | 76 | 21.84 | 6 of 19 | 3 of 3 |

Shared counts exclude unknown categories. These categories do not identify
individual vehicles, mounts or geographic corridors. Listed time is inventory
only. No hours count toward independently reviewed event-free exposure.

The [reproduction guide](https://github.com/OpenLKA/BATON/blob/d512acd72b094786a35299cca5f7dd2bbc21f6f1/REPRODUCE.md)
calls the sample open. At inspection both the
[full release](https://huggingface.co/datasets/HenryYHW/BATON) at
`983ebdc446a56051180d867b24b8aac1a4bfd0c8` and the redirected
[sample](https://huggingface.co/datasets/MOTIF-Lab/BATON-Sample) at
`0bc180af1910fc7c53b78388bf10fffbbddec657` reported manual access.
We did not submit a request, accept terms or obtain paired training data.
No validation or test signals or labels were read. With authorized access,
verify the mapping to training routes, clock alignment and units before
using any rule-derived actions for auxiliary training. Keep independent
severity review separate.

### Q-Brake — candidate braking references

[Baptista et al., Q-Brake v1 (2026)](https://data.mendeley.com/datasets/4m5h6bv5s4/1),
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
We matched 25 original folders to 25 processed folders by session name and
checked 93 unique nonempty instrument file entries by publisher digest.
Instrument roles here are inferred from the filenames and release description.
Of 25 sessions, 24 list phone IMU, 23 each list vehicle IMU, wheel speed and
pedal. **22 list all four**, two list just the phone and one lists only
the three vehicle instruments under the selected naming patterns.

The acquisition protocol and sensor description downloads returned HTTP 403
on this host. No Q-Brake signals were fitted or treated as labels. File
co-occurrence cannot verify phone cadence, clocks, axis calibration, driver
identity or independent severity. The reported 180 Hz applies to the vehicle
IMU. Verify those details within each eligible session before estimating
braking strength. Pedal signals cannot substitute for a calibrated reference.

## Host export and decision

Both fixed ONNX graphs ran on every development history with the CPU
execution provider. We used opset 18 and symmetric per-channel weight
quantization with signed int8 QDQ and MinMax activation ranges fitted only
on development histories. Both graphs passed ONNX checks. The second
contained int8 initializers and dequantization operators.
The final exporter removes PyTorch stack traces containing local paths.
Both final graphs matched the initial graphs after excluding this metadata.

| Batch-one graph | Bytes | Worst absolute forecast difference from PyTorch |
| --- | ---: | ---: |
| float32 | 26,808 | 0.000000358 |
| int8 | 32,356 | 0.0869142 |

The int8 graph grew by 5,548 bytes. These differences measure standardized
regression outputs. The v1 probability drift threshold cannot be applied.
The [v1 rejection](EVENTNET_MOBILE_V1.md) and all acceptance gates stand.
Two independent host processes produced identical checkpoint, graph and
aggregate report bytes. Cross-platform binary identity is unverified.

This pilot contributes **zero** eligible evaluation windows. Keep the
six-axis research input separate from the proposed
[four-channel vehicle-frame contract](EVENTNET_INPUT_QUALITY_V2.md).
A future classifier still needs permission for its intended use, native
quality and parity, independently reviewed events and ordinary exposure,
calibrated severe references, and fresh driver holdouts frozen before fitting.
Do not join unrelated drives across sources to manufacture paired truth.
Only an eligible classifier can establish class metrics, false severe events
per hour, calibration, probability drift and physical mobile performance.
No APK, device run, runtime change or redistribution of data or models.

## Reproduction

Use the isolated CPU and mobile requirements in [ml](../../ml/README.md).
The report hashes tracked code, requirements and manifest text with LF
line endings. The six downloaded inputs keep exact byte checks. Use the ignored
`ml/data/private/eventnet-v2-pilot-01/` directory. The runner operates
offline and verifies sizes and SHA-256 against the input manifest before
parsing. To reconstruct the same public snapshots where access permits:

1. Use the two pinned InterestingITS paths under
   `resolve/<revision>/<directory>/`. Check each full length and LFS digest
   against the manifest. Request bytes 0 through 8388607 twice per file.
   Require HTTP 206, matching Content-Range and identical bytes. Save as
   `interesting-<filename>.prefix`. Full object identities come from
   publisher metadata. Only the prefixes were hashed locally.
2. At the pinned BATON Git revision, take `benchmark_v2/split_cross_driver.json`
   and the resolved LFS object for `benchmark_v2/routes.csv`. Verify against
   the publisher's `CHECKSUMS.sha256`. Keep their bytes unchanged as
   `baton-split.json` and `baton-routes.csv`.
3. For Q-Brake, use the public metadata base
   `https://data.mendeley.com/public-api/datasets/4m5h6bv5s4`. From
   `/folders/1`, sort by id and project fields in order id, parent_id, name
   into `qbrake-folders.json`. For each immediate child of original_data,
   read `/files?folder_id=<id>&version=1` with Accept
   `application/vnd.mendeley-public-dataset.1+json`. Filter filenames with
   case-insensitive `^(imu_\d+_SMC|IMU_data|brkpedal_status|wheelSpeed_\d+)\.csv$`.
   Project session (child name), signal (filename with `_\d+` removed),
   bytes (content_details.size), sha256 (content_details.sha256_hash) in
   that order. Use PowerShell (en-US) `Sort-Object { $_.session + '/' + $_.signal }`
   for `qbrake-sensors.json`. Both JSON arrays use `ConvertTo-Json -Compress`
   and UTF-8 without BOM or trailing newline. If catalog or ordering drifts,
   investigate the discrepancy before considering a new version.

```sh
python -m ml.eventnet_v2 --root ml/data/private/eventnet-v2-pilot-01 --run-name repeat-a
python -m ml.eventnet_v2 --root ml/data/private/eventnet-v2-pilot-01 --run-name repeat-b
python -W error::ResourceWarning -m unittest tests.tool.test_eventnet_v2
```

Compare all four files in each ignored `ml/checkpoints/eventnet-v2-pilot-01-repeat-*`
directory. Existing runs cannot be overwritten. The committed report contains
aggregates and hashes only. CI uses generated signals and catalogs.
