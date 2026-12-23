# M7.4 public dataset review — 2026-12-23

**Decision.** M7.4 remains blocked. None of the releases reviewed establishes
all the evidence needed for a new EventNet candidate. The strongest leads
cover different parts of the problem. A braking label from one drive cannot
validate a phone recording from another.

## What would qualify

- Verify permission for the proposed training, evaluation and model distribution.
  Research-only terms require a separate decision about permitted use.
- Link each recording to a driver group before windowing. Keep evaluation drivers
  independent of fitting, selection and calibration. The six-driver allocation
  in the collection plan is a planning example.
- Establish equivalent units, mounting, calibration, time base, source gaps and
  sensor quality for vehicle-frame acceleration and yaw. The current proposal
  uses six-second windows on a 100 Hz grid. Its 50 ms interpolation limit applies
  to actual brackets. Nominal sampling rates alone cannot establish eligibility.
  See the [native input proposal](EVENTNET_INPUT_QUALITY_V2.md).
- Match the same intervals to independently reviewed maneuver labels, a calibrated
  physical reference for severity and continuous reviewed ordinary driving.
  Computing false severe events per hour requires the eligible reviewed duration.
  See the [evidence protocol](EVENTNET_EVIDENCE_COLLECTION_V1.md).

## Three leads worth revisiting

**Q-Brake v1 — braking reference.** The publisher reports 12 controlled trips
and 13 naturalistic trips in one electric quadricycle. Smartphone streams
coincide with a 180 Hz vehicle IMU, 100 Hz wheel encoders and a 10 Hz pedal load
cell. The 180 Hz figure applies to the vehicle instrument. The release describes
instructed intensities and automated annotations. Driver assignments, phone
timing and quality, independent strength calibration and review of ordinary
intervals remain unverified. Pedal force alone cannot establish deceleration.
The release lists CC BY-NC 4.0. The public file listing identified the README,
but its download returned HTTP 403. [Publisher record](https://data.mendeley.com/datasets/4m5h6bv5s4/1)

**BATON — driver separation.** The frozen benchmark covers 150 drivers over
162.1 hours with 100 Hz vehicle-mounted IMU and CAN data. Its action classes
come from rules. One expert checked 500 windows blind. That check covers
coarse actions such as braking and turning. Independent severity labels and
reviewed event-free time remain unverified. The raw tier requires access
approval. The data carry CC BY-NC 4.0 and the datasheet prohibits scoring
identifiable individuals. [Datasheet](https://github.com/OpenLKA/BATON/blob/d512acd72b094786a35299cca5f7dd2bbc21f6f1/DATASHEET.md)
and [paper, section on driving actions](https://arxiv.org/html/2604.07263v2)

**InterestingITS — phone measurements.** Six phones observed the same 12 hours
of vehicle operation across 14 recordings, with RTK and OBD speed references.
The authors report all 84 annotation files empty. The published Galaxy S10
accelerometer example schema contains two time fields and three axes, with
no per-sample accuracy field. The reference schema describes positioning and
speed quality. Other files would need their own quality review. The release
lists CC BY 4.0. [Dataset card](https://huggingface.co/datasets/InterestingITS/smartphone_in_vehicle_multisensor/blob/a54f2a8da8089ecf9faa53495877ab3413871581/README.md),
[accelerometer schema](https://datasets-server.huggingface.co/info?dataset=InterestingITS%2Fsmartphone_in_vehicle_multisensor&config=smartphone_accelerometer)
and [reference schema](https://datasets-server.huggingface.co/info?dataset=InterestingITS%2Fsmartphone_in_vehicle_multisensor&config=ground_truth)

## Other candidates

| Source | Evidence and decisive gap |
| --- | --- |
| [SPDO](https://huggingface.co/datasets/spdo-benchmark/spdo-eval) | The study has 50 drivers. Two reviewers annotated causes for 237 braking events. The listed telemetry includes acceleration at about 25 Hz and omits gyro. Control stills cannot supply reviewed driving hours. Access requires a data use agreement. |
| [MOTOR v1.2](https://huggingface.co/datasets/varunpaturkar/MOTOR/blob/6b88c5ea092c3d331084175ecb0098035e2b1b07/README.md) | The card describes 16 riders and mentions accelerometers. Its released 30 Hz clip schema lists gyro and GPS only. Recheck when continuous telemetry ships. CC BY-NC 4.0. |
| [IndiGo](https://link.springer.com/article/10.1007/s44430-025-00013-1) and [NISER terms](https://www.niser.ac.in/~smishra/project/swayansaasita/Terms.md) | The paper describes scooter IMUs and contextual risk labels. Independent strength review and rider grouping remain unclear. Full access requires registration for non-commercial research or education. The preview server failed certificate validation. |
| [BYD BMI160 v1.0.0](https://doi.org/10.5281/zenodo.20807506) and [author mirror](https://www.kaggle.com/datasets/dinupadevinda/byd-atto-bmi160-imu-driving-events/versions/1) | CC BY 4.0. The author reports about 20 Hz, ten event-focused sessions and button marking. A lane-change background code cannot establish reviewed ordinary exposure. |
| [VZCrash](https://huggingface.co/datasets/vzc-research-chapter/VZCrash) and [sampling method](https://arxiv.org/html/2606.06074v1) | Three reviewers classified triggered 100 Hz clips for collisions, near misses and normal driving. This selection lacks continuous exposure and EventNet strength labels. CC BY-NC 4.0. |
| [TWIN-SAFE](https://doi.org/10.5281/zenodo.17279578) | Trip scores and event summaries omit the linkage needed to hold out drivers. |
| [Unicamp Driveset](https://doi.org/10.5281/zenodo.18416687) | Android motion at 100 Hz from one driver. Simultaneous channels cannot supply independent drivers. |
| [Reckless Motorcycle Riders](https://github.com/vegatama/Reckless_Data/blob/e9ecec2daa65dec35f4779ede988a1c11b66fa1d/README.md) | Scripted normal and aggressive repetitions on two motorcycles. Independent rider groups, severity calibration and continuous exposure remain unverified. |
| [Aggressive Driving Behavior IoT Data](https://doi.org/10.21227/1drh-j467) | The CC BY 4.0 DOI record lists accelerometer, gyro, GPS and OBD. Sampling, quality, grouping and independent label methods remain unresolved from the record. |

## Review scope

This search extended the [November review](EVENTNET_REMAINING_SOURCE_TRIAGE_V1.md)
through DataCite, research papers, publisher catalogs, GitHub, Hugging Face and
Kaggle. The table records selected leads. Inspection covered public documentation,
metadata and schemas only. No recordings, terms acceptance, split assignments,
training or evaluation were involved.

The InterestingITS schema responses both reported the revision in the card link.
The BYD mirror at version 1 supplied two documentation files. Their SHA-256
digests are `75a0af7ae799dbfe5c4100003cf2d810e152c2e9010fae3a6c99264e204628c6`
for `README.md` and `78cf0c7901e1101a60fc6a1d15369d3d511c5d6d793728c0e63289515fdc5180`
for `metadata/collection_protocol.md`. These hashes cover the mirror documents only.
