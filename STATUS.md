# Traelyx — Current Project State

> Keep this file short. It is meant to be inexpensive agent context. Update facts, not prose history.

## Current phase

**M8 release readiness active — M7 acceptance prioritized and distribution held**

The maintainer prioritized resolving M7.4 and M7.5 before further release work
on 2026-12-21. M7.4 is blocked on qualifying independent evaluation evidence.
M7.5 remains dependent on an accepted model. See the
[M7 acceptance plan](docs/exec-plans/active/M7_EVENTNET_ACCEPTANCE_FOLLOWUP.md).

The [synthetic M7.4 benchmark](docs/reference/EVENTNET_SIM_V1.md) reproduced
on 2026-12-26. Int8 weight storage with float computation passed synthetic
numerical checks, three Android emulator and three physical ARM64 trials.
Static int8 failed. Native input quality, sustained battery cost and
real-drive acceptance remain open.

[EventNet v2 pilot 01](docs/reference/EVENTNET_V2_PILOT_01.md) reproduced
on 2026-12-23. The InterestingITS motion forecast lost to persistence on
184 development windows. BATON and Q-Brake contributed metadata only.
No new event classifier or eligible evaluation windows resulted.

The [2026-12-24 transfer diagnostic](docs/reference/EVENTNET_V2_TRANSFER_01.md)
replayed both graphs on one previously inspected Zenodo trip. Simple
persistence halved forecast error. Direct motion strength matched or exceeded
the neural ranking on 35 annotated intervals. Pilot 01 stays retired.

Prior maintainer decision (2026-11-17): wrap feasible M7 engineering, define a
future ordinary Tecno/Redmi diagnostic trip, then proceed to M8 hardening and stop
before main distribution. This supersedes the earlier acceptance-before-M8 order.
M7 is not formally complete: M7.4/M7.5 and M6.8 acceptance carry forward;
unaccepted sensor inference stays disabled and local neural narration unavailable.
M8.1's bounded Android matrix is complete (2026-11-18): isolated Pixel/Tecno
stationary matrices, process recovery, fixture cleanup and preservation checks
pass. Local validation passes (592 Flutter, 528 app-native plus 68 dependency and
seven operator tests, lint/build/contracts). All four source CI jobs 44168836701
pass for `63d4826`, including QA/ordinary package isolation and both app builds.
That M8.1 matrix changed no production recorder behavior, schema or wake/sampling.
Physical deep-suspend/OEM/vehicle and battery gates remain unverified. See
`docs/exec-plans/active/M8_ANDROID_HARDENING.md`. M8.2 is complete at its bounded baseline scope:
The initial unplugged run exposed ~263-second motion gaps without GPS fixes.
Recorder CPU policy v1, unit/native tests, app/profile lint and lease lifecycle
checks pass. The corrected 602-second locked/unplugged recording passes frozen
motion continuity, cleanup and main preservation; CPU is ~41% of one core and
battery change is one coarse level step. Idle suspend and intermittent GNSS are
explicit limits. Final profile replay/DB and ordinary APK inventory pass. All four
source CI jobs 44239049290 pass for implementation `dfc316a`, including QA profile
build/lint, ordinary isolation, native tests and both builds. No schema migration,
new dependency or main-app installation; normal WAKE_LOCK permission is added. See
`docs/reference/PERFORMANCE_BASELINE_V1.md`.
Details: `docs/exec-plans/active/M8_PERFORMANCE_BASELINE.md`.
Recorder CPU profiling and longer unplugged battery/continuity validation are
deferred pre-release requirements in NEXTSTEPS and the release checklist.
M8.3 privacy/security audit is complete in
`docs/exec-plans/active/M8_PRIVACY_SECURITY_AUDIT.md`. Source `c29bde9` repairs
private-database backup eligibility and rejects noncanonical auth callback
authorities; `711cb27` corrects platform-helper audit scope/adds negative coverage.
Local 596 Flutter/601 native/nine Python audit tests, analysis/lint/builds and
packaged policy pass. All four source CI jobs 44244638894 pass, including the
17-table/nine-probe PostgreSQL audit and independent release APK policy. No schema,
dependency, permission addition or ordinary phone install. Historical backups,
OEM/hosted behavior remain unverified; private reporting setup is a release gate.
M8.4 database upgrade rehearsal is complete in
`docs/exec-plans/active/M8_DATABASE_UPGRADE_REHEARSAL.md`. Source `d7d2e18` repairs
non-atomic migration DDL/version publication. All23 populated/retry/refusal cases,
619 local Flutter tests, analysis/build/contracts and packaged policy pass; all
four source CI jobs 44267925802 pass, including cross-host row-digest comparison.
Schema remains4; no new dependency/permission or ordinary phone data/install.
Hot-WAL, power/process-kill and signed APK upgrade testing remain unverified.
M8.5 is complete in `docs/exec-plans/active/M8_FAILURE_UX_PASS.md`: live GPS/save
warnings, visible provider settings feedback, corrupt-route reread and bounded
cloud/queue guidance. Local analysis, 636 Flutter tests, builds/contracts/policy
and all four source CI jobs 44277975977 (`3fab329`) pass, including eight Linux
large-text captures. Product repair `40debce` and capture correction `3fab329`
add no dependency, schema, permission, recorder/scoring or payload change.
No device/account/provider interaction; actual keyboard/OEM/fault recovery and
live provider acceptance remain unverified. M8.6 is complete in
`docs/exec-plans/active/M8_RELEASE_KEYSTORE_CUSTODY.md`: explicitly authorized local
key creation and actual physical-phone byte/readback private-key proof pass after
private password/recovery input. Only public certificate metadata is pinned;
private key/password remain outside Git. All 26 local custody tests/contracts and
four source CI jobs 44335799328 (`0d3243f`) pass. Password recovery is separately
maintainer-attested; phone-folder sync/access and future media survival remain
unverified. No ordinary app/data replacement. M8.7 is complete in
`docs/exec-plans/active/M8_SIGNED_APK_BUILD.md`: three clean-source local ABI APKs
pass pinned certificate/v2/v3 verification, checksums, payload equality, alignment
and all three packaged privacy audits after owner-only password entry. All 40
local custody/APK tests, analysis/syntax/contracts and all four source CI jobs
44343328446 (`6409795`) pass. Public evidence records artifact/config/tool hashes;
private material remains outside Git. M8.8 is complete in
`docs/exec-plans/active/M8_CLEAN_INSTALL.md`. A fresh API 37 x86_64 emulator with
16 KiB pages passed signed install, accountless offline permission setup,
screen-off synthetic recording, verified export and local History reopen after
cold relaunch. Physical devices and the saved Pixel AVD were untouched.
M8.9 is complete in `docs/exec-plans/active/M8_SIGNED_UPGRADE.md`. On the same
offline emulator, the signed x86_64 upgrade 4001 → 4002 preserved app identity,
permissions, raw retention and the original 80-chunk trip byte for byte. A new
trip saved and both completed entries appeared in History. All 40 local signing
and custody tests, repository contracts, candidate audits and all four source CI
jobs 50512854737 (`426cc3c`) passed. Signed-in provider paths remain untested.
No runtime or schema change. M8.10 checks for the staged candidate are recorded
in `docs/exec-plans/active/M8_RELEASE_READINESS.md`. Actual candidate signatures,
checksums, APK size and packaged privacy rechecks passed. GitHub private
vulnerability reporting is enabled and verified, with instructions in
`SECURITY.md`. The signed ARM64 APKs passed offline install, recording and
in-place upgrade under emulator translation, preserving the first trip archive
byte for byte. A 30-minute unplugged Tecno recording completed with 3,325
verified chunks and about 40% of one CPU
core. Two later runs finalized 1,834 and 1,843 intact chunks before Android
terminated the isolated QA process during idle. Motion rates and GNSS
availability differed from the first run. The third run recovered the finalized
recording checkpoint and counted four screen-on probes. A separate idle-only
diagnostic had a 217-second CPU suspend after PowerManager forcibly removed
the QA wake lock.
The removal policy and the earlier process terminations remain unexplained.
A natural-idle trial passed a separate 180-second unplugged, screen-off window
with 140.368 seconds of CPU suspend. An earlier paired run passed recording.
Android suspended post-finalization QA validation and delayed the idle
handoff until after reconnect. The revised protocol passed the full 35-minute
Tecno run. All 180 recording probes were screen-off across 1,807.727 seconds,
and the idle handoff followed finalization by 26 ms. Android reported 178.215
seconds suspended in the 180-second passive window. The reconnect inspector
and host decoder verified 1,835 intact chunks. The recorder decision is to defer
optimization for a limited local-first preview, with field efficiency and the
earlier higher CPU observations documented. The three APKs were rebuilt and
signed from license-bearing source `9c07cbb` and were byte-identical to the
tested APKs. The local release materials include [Apache-2.0](LICENSE) and the
packaged notices. Carried acceptance and publication require a maintainer
scope decision and separate publication authorization.
The offline emulator rollback rehearsal restored both synthetic trips and all
35 raw chunks. The exact signed ARM64 APK then passed a native offline clean
install and screen-off recording on the Tecno. After the test, the original
development APK and trip history were restored and verified. Native signed
upgrade and broader OEM acceptance remain open. The exact staged x86-64 APK
passed a fresh offline screen-off recording and History smoke test. Current
candidate checks are complete at the tested scope. M7 acceptance, release-scope
decisions, and publication authorization remain open.
An invited [diagnostics email pilot](docs/reference/DIAGNOSTICS_EMAIL_PILOT_V1.md)
is ready for the existing redacted summary export. The signed candidate's
synthetic JSON passed intake and the maintainer confirmed email delivery.
See `docs/reference/M7_HANDOFF_V1.md` and `M7_WRAPUP_HANDOFF.md` in active plans.

Maintainer-authorized sequencing exception (2026-11-11): M7.1 and subsequently M7.2 development may
proceed while M6.8 physical active-driver, recovery, performance and mounted/
vehicle/OEM acceptance stays open; vehicle work remains deferred. This waives
no Guardian gate and authorizes no live operation. M6.1–M6.7 remain complete.
See `docs/exec-plans/active/M7_ML_COMMENTARY.md`.
On 2026-11-14 the maintainer authorized continued M7.5 foundation development
with model acceptance deferred. Production model integration remains gated;
M7.6–M7.8's isolated experiments and M7.9's local correction/export pipeline
are complete, along with M7.10's bounded reviewed-wording cloud path (2026-11-16).
M7.11 architecture is complete; real model activation remains performance-gated. M6.8 stays open.

**Reliability repair (2026-09-27):** The reported long-trip save/startup crash was Android heap exhaustion during whole-trip catalog decoding on the main thread. Streaming metadata verification and a native worker fix that path. A data-preserving update recovered the real 45m27.075s trip into history: all 4,290 chunks match the pre-fix private backup byte-for-byte, with no corruption or ordering flags; cold relaunch passes. A two-million-sample regression passes under a 96 MiB heap, targeted Flutter tests pass (28), and analysis is clean. No schema migration, sampling change or upload occurred. A fresh long drive with the repaired build remains untested.

## Test-device setup

Maintainer clarification (2026-11-16): M6 used the existing Android Studio
Pixel 10 Pro emulator and the physical Tecno Pova 5 Pro through ADB. Earlier
records call the emulator `Pixel_10`; verify its current AVD name and device
serial before targeting it. Reuse this setup for suitable authorized QA and
preserve its accounts, pairing and app data. A separate fresh AVD is appropriate
when test isolation is needed. M7.9 used the temporary generated-data-only
`TraelyxM79` AVD, now shut down; it did not replace or modify that existing setup.

## Working

- M7 wrap-up (2026-11-17): pinned, read-only aggregate sensor-quality intake for
  normal `.tripdebug` exports; legacy inspector output preserved. All 42 affected
  host tests pass, including 13 new privacy/mutation/quality regressions. Future
  ordinary single/dual-phone diagnostic procedure and distribution-hold ledger
  defined. Repository validation passes. No device, new real-source experiment,
  sensor correction, runtime or app change. All four source CI jobs 44090880412
  pass for `1bb6bdf`, including app/native/debug/release validation and the existing
  generated experiments. M8 hardening is activated with M7.4/M7.5 acceptance
  deferred; distribution remains held. Evidence: `docs/reference/m7-wrapup-v1-result.json`.

- M7 Tecno parked software pilot (2026-11-17): API34 capture, stop/pause/reopen,
  retained journals and local export verified through ADB without a camera.
  A two-run cancellation check found a pilot-only selection reset; v1.0.1 repairs
  it, with physical picker/byte checks and a platform-only Android lifecycle
  regression passing. All 29 affected host tests, both pilot/test APK builds,
  lint and packaged boundary pass; all four source CI jobs 44085930694 (`68d91d6`)
  pass. No main-app,
  old recording, sensor/bias, optical timing or model acceptance change. Evidence:
  `docs/reference/sync-pilot-tecno-v1-result.json` and the linked issue record.

- M7 parked sync pilot v1 (2026-11-17): separate permission-free Java marker APK,
  native boot-clock draw journals, explicit local export and exact host fit/check
  audit implemented. All 11 focused / 29 pilot+archive Python tests, generated Java
  checks, build/lint and packaged boundary pass. Authorized Pixel smoke verifies
  capture/stop/pause/reopen/preservation and byte-identical local export. All four
  source CI jobs 44077691270 (`52bd0ea`) pass. Physical optical timing, recorder
  binding and strong-event
  truth remain unverified; no physical phone, recorder/model/score/Guardian change.
  See `docs/reference/EVENTNET_SYNC_PILOT_V1.md` and `sync-pilot-v1-result.json`.

- M7 evidence protocol v1 (2026-11-17): parked preflight/capture, independent clock
  and strength evidence, blinded human review, driver-role planning, exposure and
  locked evaluation requirements now have an actionable guide and empty local
  templates. Statistical exposure examples are planning only; metric gates,
  reference instrumentation and contributor/reviewer resources remain unresolved.
  No collection, source/model admission or device/code change. See
  `docs/reference/EVENTNET_EVIDENCE_COLLECTION_V1.md`.

- M7 remaining-source triage (2026-11-17): 15 report leads reviewed against primary
  documentation/permission/schema evidence; none establishes the full native
  input, independent event/normal truth and driver-group contract. Official Kaggle
  metadata resolves Popescu CC BY 4.0 and Large-Scale CC BY-NC-SA 4.0; their two-Hz
  and label gaps remain. No archive, model, device or product-code change. Its
  collection/annotation dependency now has the protocol above; capture remains
  deferred. See `docs/reference/EVENTNET_REMAINING_SOURCE_TRIAGE_V1.md`.

- M7 Ferreira primary-source review (2026-11-17): author permission with paper/
  dataset attribution and intended SI units are established in primary sources.
  The author reports no longer having the videos and not retaining original
  device-frame samples/rotation matrices. Four metadata schemas and the reviewed
  loader do not establish driver assignment. Source remains diagnostic, with no
  native feature/model admission. No waveform, device, author contact, training
  or product-code change. See `docs/reference/FERREIRA_SOURCE_REVIEW_V1.md`.

- M7 input-quality development v2 (2026-11-17): a separate extractor admits only
  explained bounded native IMU interpolation and returns mandatory copied quality
  masks, accuracy, brackets/lookahead and calibration interpolation counts. Native
  confidence/eligibility and the strict v1 extractor remain unchanged. All 528
  native tests pass, including the original ten and nine new feature regressions.
  Lint/debug build, repository validation and all four source CI jobs 44042014141
  (`e8ad83e`, attempt 1) pass. No device, dataset, source admission, new source-model training,
  model/runtime, dependency, migration or scoring/Guardian change. See
  `docs/reference/EVENTNET_INPUT_QUALITY_V2.md`; model acceptance remains open.

- M7 feature feasibility (2026-11-17): an unwired native development extractor now
  produces copied `[1,4,600]` windows from supported M3 derived/confidence frames,
  with context/provenance/gap/configuration checks. All 519 native and 150 Python
  tests pass. A checksum-pinned 34.31 MB Zenodo trip-2 probe measures about 400 Hz,
  no gaps over 5.001 ms and 641 timing-supported six-second windows. Already
  gravity-removed acceleration, unverified native frame/quality/synchronization
  and one-driver labels prevent native model admission. No public tensor, model,
  production caller, phone/emulator operation or new dependency. Lint/debug build
  and all four source CI jobs 44035810697 (`e2b1445`, attempt 1) pass. A realistic
  offset-sensor regression also shows the strict proposal rejects native
  interpolation; feature-quality policy needs
  explicit review. See `docs/reference/EVENTNET_FEATURE_FEASIBILITY_V1.md`.

- M7 source/input qualification (2026-11-17): 22 pinned Q-Motion metadata files
  establish 81 sessions, five groups and 294 manual driving intervals. Independent
  negatives remain absent; class coverage, edited annotation overlaps, reconstructed
  phone times and source transform/preprocessing differences block direct model
  admission. Native input proposal uses existing M3 100 Hz acceleration/yaw,
  `[1,4,600]`; no extractor, split, model or quantizer is selected/wired. All 142
  local Python tests, pinned metadata checks and all four source CI jobs
  44028381119 (`fbaa36d`, attempt 1) pass. No sensor
  archive, private phone data or device used. See
  `docs/reference/QMOTION_METADATA_QUALIFICATION_V1.md`.

- M7 public-source qualification (2026-11-16): pinned CC0 Harvard sensor DB and
  CC-BY Zenodo interval files inspected locally; neither admitted to production
  training/evaluation. Harvard lacks driver/trip groups and subsecond timestamps;
  Zenodo has one driver and 129.037 seconds of labelled non-aggressive exposure.
  All 131 local Python tests and all four source CI jobs
  43911237347 (`da80f6a`, attempt 3) pass. Ordinary debug APK built
  and signature/package/API/arm64-engine checked for optional Redmi Note 9 / Android
  10 manual stationary QA. Supplied export verifies 92 chunks / 91.590 seconds,
  9,305 acceleration + 9,300 gyro samples, all status 3 with zero recorded flags;
  no GNSS fixes. Original/private copy preserved and QA-excluded. GPS cause,
  calibration and model acceptance remain open. No trip collection is available
  this week; public sources remain primary. See
  `docs/reference/EVENTNET_PUBLIC_QUALIFICATION_V1.md`.

- M7.4/M7.5 follow-up intake (2026-11-16): all 11,857 original Tecno chunks match
  the existing local backup; all 11,865 phone chunk hashes are unchanged after
  read-only inspection. Six original recordings (129.21 archived minutes) retain
  unreliable accelerometer status throughout and lack accepted event/frame
  evidence. No training/evaluation data admitted. All 120 local Python tests pass,
  including 18 decoder/intake tests; all four source CI jobs 43904210026
  (`02f2a9f`) pass. Maintainer-confirmed g
  desk readings support only a provisional calibration proposal, not a waiver.
  Public-source qualification is next; M8 remains inactive. See
  `docs/reference/EVENTNET_RECORDING_INTAKE_V1.md`.

- M7 exit audit (2026-11-16): conditionally suitable for M8 hardening with ML
  disabled; formal M7 completion remains blocked by M7.4 acceptance and M7.5
  real integration. M6.8 physical/vehicle gates remain open. No M8 activation or
  waiver. See `docs/reference/M7_EXIT_AUDIT_2026-11-16.md` for all eleven steps,
  runtime boundaries, independent provenance checks and validation limits.

- M7.11 architecture complete (2026-11-16): shared reviewed-wording contract,
  strict manifests/admission, verified no-backup artifact management and explicit
  status/removal. All 592 Flutter/509 native/105 Python tests, Pixel generated-only
  QA, builds/lint/schema checks and four source CI jobs 43886630798 (`06d0108`) pass.
  Evidence: `docs/reference/local-commentary-v1-result.json`. Production catalog
  empty; no runtime, weights, download transport or neural activation. Crypto 3.0.7
  is now direct, with no new resolved package or migration. QA app removed;
  production app untouched. Earlier model/physical/vehicle gates remain open.

- M7.10 complete (2026-11-16): optional Groq BYO-key settings, secure/no-backup
  storage, dynamic models and exact categorical request review with strictly
  selected local wording and offline fallback. All 535 Flutter/506 native/105
  Python tests, builds/lint/schema checks and four source CI jobs 43835667477
  (`4373318`) pass. Existing Pixel separate-package and personally approved live
  Groq checks pass; temporary key/app removed and production app untouched.
  Evidence: `docs/reference/cloud-commentary-v1-result.json`. No migration/new
  package or detector-model promotion. Free-form quality remains unvalidated.

- M7.9 complete (2026-11-15): source-bound local corrections, additive schema4
  with v1/2/3 preservation, parked/idle guards, default-off per-note permission,
  reviewed categorical document export and private quarantine-only receiver.
  All 503 Flutter/506 native/105 Python tests, offline generated emulator QA,
  builds/lint/schema checks and four source CI jobs 43727767552 (`46acca3`) pass.
  Evidence: `docs/reference/event-correction-v1-result.json`. No detector/score,
  ranking, Guardian, model, dependency/provider or automatic upload/training change.
  Categorical reports lack aligned features/grouping; training stays blocked.

- M7.8 generated embedding experiment complete (2026-11-15): fixed 155-parameter
  self-supervised denoiser on 408 fictional summary fixtures (200/104/104), with
  train-only normalization and 100 training pairs for each distance cutoff.
  Both embedding/summary comparator retrieve 80/80 validation programs and detect
  40/40 changed pairs. Embedding stable-pair false flags are 2/40 vs5/40, with no
  cohort regression; both abstain on all 24 missing/unsupported/stationary cases.
  The prespecified material gate requires retrieval-F1 or changed-detection gain,
  so it fails despite lower synthetic false flags; no criterion/cutoff/model was
  retuned. Test predictions remain uncomputed. Clean source `ac2e1ee` repeats
  source/checkpoint/report byte-identically locally; Linux repeats and matches
  validation metrics without a cross-platform byte-identity claim. All 99 local
  Python tests and [source CI 43716929988](https://github.com/atrx07/Traelyx/actions/runs/43716929988)
  pass: four jobs, full Flutter/native checks, both builds and ML comparisons.
  Evidence: `docs/reference/drivedna-generated-v1-result.json`. Actual weights/
  normalizer and model/vehicle/context/sensor/mount compatibility are checked
  before distance comparisons. No production dimensions, scores, runtime,
  dependency, migration, private data or device operation changed. Real style/
  deviation usefulness and all prior acceptance remain open; stop before M7.9.

- M7.7 generated experiment complete (2026-11-15), with no validated added value:
  frozen 381-parameter GRU on 318 analytical sequences, train-only normalization
  and packed lengths. On 60 labelled validation cases selective F1/coverage are
  0.6/0.6 vs experimental temporal rules' 1.0/1.0. GRU labels all four stationary/
  mixed diagnostics where rules abstain; both abstain on 20 unavailable-quality
  cases before model inference. Value gate fails; test predictions/metrics remain
  uncomputed. No post-result tuning. Clean source `657f6bc` repeats source/model/
  report byte-identically locally; Linux repeats and reaches the same decision,
  without a cross-platform byte-identity claim. All 86 local Python tests and
  [source CI 43692438655](https://github.com/atrx07/Traelyx/actions/runs/43692438655)
  pass: four jobs, full Flutter/native checks, both builds and ML comparisons.
  Evidence: `docs/reference/contextnet-generated-v1-result.json`. This bounded
  negative result is not field accuracy or a verdict on all context models.
  No app/runtime, narrator, dependency, migration, private-data or device change.
  All earlier model/physical gates remain open; stop before M7.8.

- M7.6 generated experiment complete (2026-11-15): frozen 98-parameter CPU
  autoencoder on 104 fictional-profile cases (40/32/32), train-clean normalization
  and validation-clean threshold only. Clean source `4e0fe9a` repeats native
  export and 4,732-byte safe JSON checkpoint/report byte-identically. On 16 clean
  test cases both model/rules flag zero; model detects 6/6 numeric injections vs
  native inconsistency findings on 4/6. Added signal is the two injected
  acceleration/speed mismatches, not field validation. At 0.5× diagnostic threshold
  the model flags 2/16 clean cases; no threshold was changed. It flags 0/2 mock
  signals and abstains on four corrupt cases, preserving distinct native
  platform/corruption handling. Compare strengthened deterministic alternatives
  and suitable unseen real data before any adoption. Real-drive FPR, calibrated
  anomaly probability and mobile/battery metrics remain unavailable.
  All 74 Python and 502 app-native tests plus dependency suites, compile/dependency/
  repository checks, debug build and full [CI 43689186048](https://github.com/atrx07/Traelyx/actions/runs/43689186048)
  pass: four jobs including Linux native→CPU comparison/repeats and both builds.
  Linux reaches the same qualitative decision; cross-platform byte identity is
  not asserted. Aggregate evidence: `docs/reference/integritynet-generated-v1-result.json`.
  Models/features stay ignored; no new dependency, app runtime, migration,
  private data, phone operation or production inference. All prior acceptance
  gates remain open. Stop before M7.7.

- M7.5 foundation validated (2026-11-14): versioned provider/audit boundary, generated-only
  evaluation and explicit rules-only production audit. No model/runtime is
  enabled or bundled. Rejected/experimental manifests and limited/invalidated
  quality never initialize providers/features; bounded inputs, probabilities,
  identity/time/schema binding, sanitized failures and cancellation are checked.
  New native status audit persists in existing local analysis JSON; Flutter
  accepts legacy absence and rejects non-disabled model payloads. Event/scoring
  semantics and historical results remain unchanged. All 501 app-native tests
  plus dependency suites, 19 local-analysis/ranking Flutter tests, full analysis,
  formatting/repository checks, debug APK and app lint pass locally. Full source
  [CI 43615278473](https://github.com/atrx07/Traelyx/actions/runs/43615278473)
  (`3046201`) passes all four jobs, including full Flutter/native tests,
  debug/release builds, generated ML/standalone APK, cloud/Edge and artifact gates.
  Aggregate evidence is `docs/reference/hybrid-event-evidence-v1-result.json`.
  No dependency, migration, phone, recorder, network or Guardian operation.
  M7.4 rejection and full model acceptance remain explicit follow-ups in the
  active M7 plan. M7.5 real-model integration is not complete.

- M7.4 implementation/physical evidence recorded (2026-11-14); numerical
  acceptance remains blocked. Clean source `3e04ebe` produces two byte-identical
  graph/fixture/report runs. Float parity max error 5.73e-6 passes. The one
  training-only S8S8 QDQ export has test probability drift 0.0509469 >0.05;
  macro F1 stays 0.537838, but Brier/NLL regress slightly. Retain int8 rejection,
  with no alternatives searched or gate changes. Float/int8 graph sizes are
  20,013/22,927 bytes; the isolated arm64 debug APK is 37,371,185 bytes.
  Three TECNO LH8n/API34 generated-input runs pass native parity; warm median
  float/int8 times are 0.082–0.144/0.106–0.127 ms, with variable CPU/PSS and no
  consistent quantized speed advantage. Charging-device runs do not validate
  battery drain/hour or recorder/vehicle/OEM reliability. All 63 Python tests,
  native numeric helpers, dependency/compile/repository checks, standalone
  build/lint and packaged privacy/hash checks pass locally. Full corrected
  [CI 43611844686](https://github.com/atrx07/Traelyx/actions/runs/43611844686)
  (`140e671`, same export/harness code; lock-file newline difference recorded)
  passes all four jobs, including
  Linux export/standalone APK, Flutter/native, debug/release and cloud/Edge gates.
  Aggregate evidence:
  `docs/reference/eventnet-mobile-v1-result.json`. Runtime is optional tooling
  only: zero benchmark permissions/providers, telemetry disabled before init,
  generated inputs only, task-owned package removed, both core APK identities
  unchanged, no core private files read/mutated. No app dependency, migration,
  upload, event/scoring change or promotion. M7.5 foundation authorization
  followed separately; real-model integration remains gated.

- M7.3 experimental audit complete (2026-11-14): frozen validation-only T=
  1.1457625347025238, with two clean byte-identical calibrator/report runs.
  Model/split/normalization and decisions are unchanged. On 39 previously
  reported test tasks, NLL 2.504756→2.216558 and Brier 0.889123→0.868231 improve;
  top-label ECE 0.415610→0.416560 and source-braking classwise ECE worsen.
  Macro F1 stays 0.537838; 19/39 source-label disagreements remain. Prior scores
  are still better. Reused validation/previously observed test data are disclosed;
  no fresh-validation, causal or safety claim and no promotion. All 53 Python
  tests, compilation, dependency/repository checks, frozen-provenance/repeat and
  full [CI 43607386501](https://github.com/atrx07/Traelyx/actions/runs/43607386501)
  (`5e8d2ff`, all four jobs, including CPU/Linux, Flutter/native and both builds)
  pass. Aggregate evidence is `docs/reference/eventnet-calibration-v1-result.json`.
  No new dependency, app/schema change, device operation or upload. Severe
  events/hour remain unavailable, not zero; production acceptance stays blocked
  on normal/severe evidence. M7.4 authorization followed separately.

- M7.2 complete (2026-11-14): isolated 492-parameter CPU TCN experiment on
  publisher source v3, with driver 1/2/3 train/validation/locked-test splits
  (35/35/39 seven-row task windows). Two clean-source runs are byte-identical
  for checkpoint and report. Held-out macro F1 0.5378 vs majority 0.0851;
  Brier 0.8891 vs prior 0.7614 and NLL 2.5048 vs 1.4090 regress. Uncalibrated,
  experiment-only, production eligibility false; no aligned-time/SI/safety claim.
  All 41 Python checks, v1 byte-compatibility, repository checks and full source
  [CI 43604983837](https://github.com/atrx07/Traelyx/actions/runs/43604983837)
  (`e858ebf`, all four jobs, including CPU/Linux, Flutter/native, debug/release,
  cloud/Edge/artifact gates) pass. Optional development-only PyTorch/transitives
  are hash-pinned. No app dependency/migration, private data, device operation
  or upload. Weights/data stay ignored; aggregate evidence is in
  `docs/reference/eventnet-baseline-v1-result.json`. M7.3 authorization followed separately.

- M7.1 local dataset pipeline (2026-11-11): standard-library Python registry
  validation and bounded offline imports preserve source values/labels and
  versioned license/provenance/hash manifests. Generated corpus: 558 samples,
  18 sequences, three fictional preassigned driver partitions; synthetic-only.
  Actual CC BY 4.0 public import: 1,114 rows, publisher SHA-256 verified and
  repeated byte-identically. Missing driver/trip/time and unverified units keep
  all public rows quarantined/blocked for training. Twenty-two new dataset
  tests plus three existing inspector tests pass; downloads/imports stay ignored
  and local. No dependency, app/schema migration, private trip read or upload.
  Source `460539f` passes full [CI 42970700095](https://github.com/atrx07/Traelyx/actions/runs/42970700095): all three jobs, Flutter/native tests, debug/release-validation builds, cloud/Edge and artifact gates. M7.1 is complete; M7.2 authorization followed separately.

- M6.8 desk-safe active-driver recovery review (2026-11-11): coverage mapped;
  three missing integration tests added for Auth loss, replacement with unsettled
  IO, and cancellation beside post-trip network retries. Existing restart and
  ephemeral-consent coverage retained. All eight reviewed-flow tests and all 492
  app native tests plus dependency suites pass, with zero app failures/errors/
  skips; repository validation passes. Source `b2a3270` passes all three jobs in
  full CI 42967259142, including Flutter/native tests, debug/release builds,
  cloud and Edge checks. This bounded review is closed. Test-only change: no
  device or production operation, runtime/schema/dependency change.
  Physical/vehicle gates remain deferred/open; M6.8 is incomplete. See
  `docs/reference/GUARDIAN_DRIVER_RECOVERY_REVIEW.md`.

- M6.8 terminal server-rejection/recovery passed and closed (2026-11-11): one
  Pixel own-session server revocation and one ordinary SDK refresh triggered
  native cleanup with retained encrypted revoke work. Original-owner sign-in
  reconciled only Pixel without automatic registration; fresh personal consent
  restored its receiver. Ordinary pilot-off build, both original signed-in
  accounts, local registration and authenticated guardian pairing reload pass.
  Exact replacement receiver/provider bytes survive restoration; all 11,865
  Tecno recorder files and its receiver/provider hashes are unchanged. Its eight
  accidental chunks remain preserved/excluded through private
  `.dart_tool/qa-ignored-trips.local.json`; historical 11,857-file proof retained.
  Final hosted 0/0/0/2/2/1/1, receiver roles 2/1/1, flags false; no worker file,
  driver vault or recorder. Probe-only wrapper-identity repair `065fc8e` passes
  21 targeted checks, all 474 Flutter tests, analysis/configured build and full
  CI 42674469155 (native/debug/release/cloud/Edge). Ordinary Auth behavior,
  policy, schema and dependencies are unchanged; no alert or trip upload ran.
  Active-driver and deferred physical/vehicle gates remain; M6.8 stays incomplete. See
  `docs/reference/GUARDIAN_TERMINAL_REFRESH_CHECK.md`.

- M6.8 passive hosted access-token rollover passed (2026-11-09): Pixel observed
  the normal SDK refresh and original expiry boundary after 43 minutes. Ordinary
  pilot-off app restored; both original accounts remain signed in. Pixel's
  read-only pairing reload/local registration and exact receiver/provider/zero
  recorder file checks pass, including after a stalled-emulator cold boot with
  saved data. Tecno's receiver/provider and all 11,857 original recorder hashes
  are unchanged; eight added chunks are the maintainer's accidental short trip,
  preserved and excluded from QA selection in the private ignored
  `.dart_tool/qa-ignored-trips.local.json`. Do not rebaseline away that distinction.
  Final hosted counts 0/0/0/2/2/1/1 and both flags false; no worker file,
  driver vault, recorder, send, registration or upload. Twenty-one new checks,
  all 453 Flutter tests, analysis, configured probe build and full source
  CI 42606731458 (`1e936e8`) pass. Terminal rejection/revocation, active-driver
  and deferred vehicle gates remain open. See
  `docs/reference/GUARDIAN_PASSIVE_REFRESH_CHECK.md`.

- M6.8 SDK refresh boundary repair validated (2026-11-09): a generated-session
  HTTP 503 regression reproduced SDK diagnostics entering the identity stream
  while Auth remained signed in. Adapter now re-samples current identity;
  terminal Auth loss still triggers cleanup. Account distinguishes ended sign-in
  from retryable failure and ignores replacement-owner refresh feedback. Eleven
  new checks, all 432 Flutter tests, analysis, configured build and full source
  [CI 42601051068](https://github.com/atrx07/Traelyx/actions/runs/42601051068) pass.
  Ordinary updates/startup preserve both sign-ins and receiver/provider bytes,
  Tecno's 11,857 recorder hashes and Pixel's zero files. No driver vault/recorder;
  hosted baseline 0/0/0/2/2/1/1 and flags false. Verified same-byte CI download
  remedies preserve dependency versions, checksums and repository policy.
  No live expiry/revocation, activation, alert or upload. Natural hosted expiry
  and deferred physical/vehicle gates remain. See
  `docs/issues/2026-11-09_auth-refresh-identity-stream.md`.

- M6.8 third-account replacement/recovery passed (2026-11-09): real SDK callback
  cleared Pixel's local recipient/provider, retained its journal and server row;
  ordinary third-account pairing/inbox was empty and unregistered. Local Sign out
  preserved both original device rows. Original-owner sign-in reconciled the old
  receiver without auto-registration; fresh personal consent restored it. Ordinary
  build and both original signed-in accounts restored, replacement bytes preserved,
  final baseline 0/0/0/2/2/1/1. Tecno's 11,857 recorder/receiver hashes unchanged;
  both driver vaults absent and flags false. No alert/upload/runtime fix. Sixteen
  new regressions, all 421 Flutter tests, analysis and configured build pass. Source `4fb65f6`
  passes full [CI 42495776651](https://github.com/atrx07/Traelyx/actions/runs/42495776651).
  Live scope closed; natural Auth expiry and physical/vehicle gates remain open.
  See `docs/reference/GUARDIAN_RECIPIENT_ACCOUNT_SWITCH_CHECK.md`.

- M6.8 interruption recovery passed (2026-11-08): Pixel restarted with saved
  data and unchanged sign-in/receiver bytes. Tecno was signed out; Auth-loss
  cause is unknown, all 11,857 recorder hashes unchanged. One hosted receiver
  was expired. Personal same-account sign-in reconciled that row, fresh receiver
  consent restored it, and ordinary pilot-off build preserves the replacement
  bytes. Both devices are authorized/online, both accounts signed in, no driver
  vaults/recorders and final counts 0/0/0/2/2/1/1. Both flags stayed false; no
  alert or upload. No code fix. See `docs/reference/GUARDIAN_RESUME_20261108.md`.

- M6.8 offline sign-out/recovery check passed (2026-10-21): one ordinary Pixel
  offline Sign out cancelled while retaining Auth/receiver bytes and server row;
  original network switches and validated connectivity were restored. One online
  retry revoked the receiver and signed out. Same-account sign-in did not
  register automatically; fresh personal consent restored the receiver.
  Ordinary pilot-off build is restored with identical replacement bytes and
  signed-in/network/local registration checks passed. Tecno's 11,857 recorder
  files and receiver/provider bytes are unchanged; its final UI remained locked
  and was not reverified. Thirteen operator tests and 45 cleanup regressions pass.
  Source `2dc7198` passes all three jobs in
  [CI 39613840508](https://github.com/atrx07/Traelyx/actions/runs/39613840508).
  Both hosted flags stayed false, final baseline is 0/0/0/2/2/1/1 and no worker
  file exists. No alert, trip upload or runtime/schema fix. Live scope closed;
  natural expiry, third-account and physical/vehicle gates remain open. See
  `docs/reference/GUARDIAN_RECIPIENT_OFFLINE_CHECK.md`.

- M6.8 controlled Auth-loss/reconciliation check passed (2026-10-21): one
  reviewed Pixel raw SDK sign-out confirmed local cleanup, retained the encrypted
  revoke journal and left its old server receiver row intact. Ordinary startup
  after sign-in to the same account revoked that row without automatic
  registration; fresh personal consent restored it. The ordinary pilot-off build
  is restored and both accounts are signed in, with identical replacement
  receipt/provider bytes.
  Tecno's 11,857 recorder files and receiver/provider hashes are unchanged;
  Pixel has zero recorder files, both driver vaults absent and hosted baseline
  0/0/0/2/2/1/1. Both functions stayed false; no alert or trip upload. Ten new
  regressions, all 405 Flutter tests, analysis and configured probe build pass;
  source `2f200f1` passes full
  [CI 39584283376](https://github.com/atrx07/Traelyx/actions/runs/39584283376).
  No ordinary runtime/schema/backend-key change. Natural expiry, live network
  failures, third-account switching and physical reliability remain open; see
  `docs/reference/GUARDIAN_RECIPIENT_AUTH_LOSS_CHECK.md`.

- M6.8 receiver lifecycle check passed (2026-10-21): reviewed Pixel sign-out
  removed its server row and local receipt/provider state. Same-account sign-in
  preserved pairing without automatic registration; fresh user consent restored
  the receiver. Ordinary pilot-off build is restored with the new receipt/provider
  bytes unchanged; both accounts are signed in. All 11,857 Tecno recorder files,
  its receipt/provider state and zero Pixel recorder files are preserved; both
  driver vaults absent. Final hosted baseline is 0/0/0/2/2/1/1; both functions
  stayed disabled and no alert or trip upload ran. Preparation's 45 targeted tests
  and configured build pass. No runtime/schema/key change. Unexpected Auth loss,
  failure recovery and physical reliability remain unverified live; see
  `docs/reference/GUARDIAN_RECIPIENT_LIFECYCLE_CHECK.md`.

- M6.8 two-account delivery/inbox check passed (2026-10-21): one reviewed
  synthetic event and one data-only FCM to the existing Pixel guardian; normal
  receipt, generic notice/tap, both authenticated inbox roles, recipient-only
  Open action and Tecno's viewed status pass, attempts=1. Both functions closed
  within 90 seconds; worker retired (old credential 401/local copy deleted),
  exact cleanup passed and final counts are 0/0/0/2/2/1/1. All 11,857 Tecno trip
  hashes and its receiver vault are unchanged; Pixel has zero trip files and
  retains registration. Its expected durable notice claim rewrote its encrypted
  receiver vault; both driver vaults remain absent. Ordinary source `37906dc`
  stays installed. Fixture source `8ad6be0` passes full
  [CI 39482359166](https://github.com/atrx07/Traelyx/actions/runs/39482359166).
  No runtime/schema change, native activation, driving or trip upload. Mounted/
  active-device and physical reliability gates remain open/deferred; emulator
  evidence does not replace a second physical phone. See
  `docs/reference/GUARDIAN_TWO_ACCOUNT_CHECK.md`.

- M6.8 review clarity (2026-10-19): disabled Confirm explains the next required
  choice beside its actions; a phone on a table explicitly fails the vehicle-mount
  prerequisite. Pilot status/pairing text distinguishes sending review from
  backend availability and delivery. All consent gates remain required and
  default-off. Five new regressions plus all 395 Flutter tests, analysis,
  configured pilot-off debug build and repository checks pass. Source `37906dc`
  passes full [CI 39296488417](https://github.com/atrx07/Traelyx/actions/runs/39296488417),
  including all three jobs, native/Flutter tests, debug/release APKs and artifacts.
  This closes the bounded UI correction. No native/server contract, permission
  or phone/backend state change; mounted vehicle validation remains deferred.

- M6.8 desk-safe integration coverage (2026-10-19): five synthetic cross-component
  tests cover versioned review through recording callbacks, cancellation and
  scheduled fake handoff. Old consent never constructs transport; new consent
  waits the observed window, and cancellation/Stop/restart deny stale work.
  All 489 app native tests and dependency suites pass; repository checks pass.
  Source `cd00629` passes full exact-source
  [CI 39293105212](https://github.com/atrx07/Traelyx/actions/runs/39293105212), including
  all three jobs, Flutter/native suites, debug/release APKs and artifacts. This
  closes the bounded coverage unit. No product behavior, schema, dependency,
  phone or backend state changed. Mounted vehicle validation remains deferred.

- M6.8 sending review v1 (2026-10-18): separate default-off debug pilot and
  unchecked acknowledgement; old evaluation-only consent cannot enable sending.
  Strict native version/owner fields and a debuggable-package guard bind new
  permission to the exact fresh activation, without persisting a sending flag.
  Stop, restart, owner/lease loss and failed commit deny it. ADR-0033 documents
  provider/minimized-data disclosure, cancellation and irreversible handoff.
  All 484 native app/390 Flutter tests, dependency suites, analysis, app lint,
  configured pilot-off builds and repository checks pass. The isolated physical
  Keystore/reopening/Stop proof passes with no server session or transport;
  11,857 recorder hashes and the real receiver vault are unchanged. No schema,
  dependency, permission, backend enable, live activation, alert or trip upload.
  Source `9835ad4` passes full CI
  [39147698943](https://github.com/atrx07/Traelyx/actions/runs/39147698943), including
  debug/release APKs, all three jobs and artifacts, closing this bounded review
  gate. An approved idle activation/Stop check created then revoked one real
  session (aggregate 0 → 1 → 0); events/deliveries stayed zero and both receivers
  stayed unexpired. The user then clarified the phone was resting on a desk, so
  this verifies session cleanup only, not the mounted-consent or driving gate.
  Stop reports success and local monitoring off; the driver vault is absent.
  The ordinary pilot-off build is restored, sign-in retained, and all 11,857
  recorder hashes plus the receiver vault unchanged. Both backend flags remain
  false. Properly mounted review, live cancellation, active recording and
  reliability validation remain pending; no drive or alert send occurred.
  The maintainer deferred mounted/vehicle checks on 2026-10-19; continue desk-safe
  synthetic integration coverage while retaining those acceptance gates.

- M6.8 serialized dispatch scheduling (2026-10-18): one cancellable wake combines
  observed cancellation timing, retry/deadline and event/lease expiry, independent
  of recorder lifetime. Relevant Stop/account changes invalidate queued permits;
  a stale abort preserves newer authority, and an unsettled IO slot survives
  replacement. Android sending is fixed false: no network runner or reservation
  is created by ordinary app operation. The final worker removes cancelled timer
  entries immediately; its queue regression detects the old retention behavior.
  All 479 native app and 384 Flutter tests,
  analysis, app lint, configured debug/test builds and repository checks pass.
  The isolated Tecno real-clock/notification scheduler proof passes using scoped
  storage and a fake transport only; 11,857 recorder hashes and the receiver vault
  remain unchanged. No dependency, schema, permission, sampling, wake lock,
  hosted activation, enable change or trip upload. Final source `a23601f` has
  full green CI [39140377015](https://github.com/atrx07/Traelyx/actions/runs/39140377015),
  including all three jobs, debug/release APKs, native/Flutter checks, server
  policies and artifacts, closing this bounded scheduler unit.
  Renewed sending consent, reviewed live activation/Stop,
  active recording and physical/two-account reliability remain open.

- M6.8 local cancellation controls (2026-10-17): pilot-only explicit check/cancel,
  strict credential-free bridge metadata and a generic private Android notice.
  Exact current lease/event authority and durable cancellation precede success;
  reserved attempts cannot be retracted. Eligibility requires an observed notice
  and a full dual-clock 30-second window; dismissal/permission loss during the
  window denies proof without reposting. Restart restores no proof. All 459 native
  app and 384 Flutter tests, analysis, app lint, configured debug/test builds and
  repository checks pass. The isolated physical notice/private immutable action,
  unbound receiver denial, full window and scoped durable cancellation proof pass.
  All 11,857 recorder hashes and the receiver vault are unchanged; normal startup
  retains sign-in with controls hidden. Source `8d346aa` has full green CI
  [39039569866](https://github.com/atrx07/Traelyx/actions/runs/39039569866), including
  both APKs, native/Flutter checks, server policies and artifacts.
  ADR-0032 documents boundaries and older-Android stale-notice limitations.
  Scheduling is attached in the following bounded unit above; no new dependency, persisted schema,
  permission request, sampling/wake change, hosted activation, enable change or
  trip upload. Accepted action under a live driver lease, active recording and
  physical two-account reliability remain later gates.

- M6.8 cleanup retention repair (2026-10-17): a synthetic destructive vault-write
  test reproduced loss of the exact server-cleanup ID after successful commit.
  The independent encrypted reservation now stays for the lease lifetime;
  outbox mutations/replacement journal first, and binding adopts readable older
  leases. Only confirmed exact server cleanup after local Stop removes a ticket.
  Nine new encrypted-store regressions pass, including readback failure,
  restart, journal failure/capacity and replacement isolation. All 438 native app
  and 377 Flutter tests, dependency suites, app lint and debug build pass.
  The isolated physical Keystore proof passes lifetime retention after scoped
  capability key/file loss, with all 11,857 recorder files and the receiver vault
  unchanged. The configured pilot-off update opens signed in. The issue and
  ADR-0030 document guarantees and limits. Source `6e4b50d` has full green CI
  [39036370579](https://github.com/atrx07/Traelyx/actions/runs/39036370579), including
  both APKs, native/Flutter checks, server policies and artifacts. No
  schema/dependency/permission change, hosted activation, enable change,
  production request or trip upload. Physical storage fault
  injection and hosted Stop remain unverified. Cancellation/eligibility and
  Android dispatch scheduling remain the next implementation gates.

- M6.8 dormant dispatch coordinator (2026-10-17): persists attempts before
  separate network work; requires current authority and a per-event handoff gate.
  One-use queued permits and exact control-worker completion checks fence owner,
  Stop and activation changes. A local ten-second deadline ignores late acceptance
  while retaining the busy slot until actual completion, bounding stuck-worker
  resource use. Twenty new synthetic cases and all 429 native app tests pass,
  as do dependency suites, app lint, debug build and repository validation.
  ADR-0031 records this boundary. Pixel restarts with saved sign-in/pairing and
  local receiver receipt; both devices have internet and report driver off with
  controls hidden. No Android runtime caller, timer, recorder/service change,
  schema, dependency, device update, activation or ingest/dispatch request.
  Source `3184303` has full green CI
  [39034069372](https://github.com/atrx07/Traelyx/actions/runs/39034069372),
  including both APKs, native/Flutter tests, server policies and artifacts. Runtime
  cancellation/scheduling and live/physical validation remain open; hosted sending
  is not enabled by this unit.

- M6.8 dormant minimized-ingest adapter (2026-10-17): validates reserved-attempt
  owner/activation/boot/time binding and the fixed HTTPS endpoint; emits only
  capability authorization and the six approved event fields. Strict bounded
  parsing rejects extra/duplicate fields and wrong-event acceptance, with separate
  authorization-denied/unconfirmed outcomes and request-buffer cleanup. Eleven
  synthetic wire/outbox regressions pass; all 409 native app tests, dependency
  suites, debug build and app lint pass. No runtime caller, scheduling, recording
  change, migration, dependency, device update or production request. Driver
  controls and hosted sending stay off. Source `ba4df40` has full green CI
  [39014126703](https://github.com/atrx07/Traelyx/actions/runs/39014126703),
  including native suites, both APK builds, server policies and artifacts. Network
  scheduling, cancellation UI and live/physical validation remain open.

- M6.8 gated driver Review/Stop (2026-10-17): a separate default-false debug
  pilot exposes account-checked driver review and local-first Stop. Ordinary and
  release builds keep the controls hidden. Review checks recorder idle state,
  disclosures/mount/axis, owner and freshness; Stop stays available during
  activation and leaves raw recording alone. A single-use token covers
  background/navigation/account interruption through foreground consumption of
  the commit result, with memoized exact cleanup and no late success. After the
  result is accepted, normal backgrounding does not revoke completed consent.
  All 376 Flutter tests, analysis, configured driver-pilot-off build and repository
  validation pass; both default-off updates retain sign-in/pairing, show local
  receiver registration and monitoring off, and hide Review/Stop controls. All
  11,857 Tecno recorder hashes and both receiver vault hashes are unchanged,
  with driver authority absent. Pixel restarted without wiping saved data;
  both accounts remain signed in and internet checks pass. The installed build
  keeps driver controls off. No new migration,
  dependency, permission, registration, live driver session, enable change, send
  or trip upload. Hosted flags were freshly read as `false`. Live pilot UI/
  activation/revoke, event-cancellation/sender, active recording and physical
  reliability remain gates. Source `14ce8af` has full green CI
  [39012717528](https://github.com/atrx07/Traelyx/actions/runs/39012717528),
  including native suites, both APK builds, server policies and artifact gates.

- M6.8 durable proposals/v2 client (2026-10-16): native code reserves exact
  owner/activation IDs in the existing encrypted revoke journal before returning
  a capability. Commit clears the reservation only after durable lease write;
  interrupted or failed work retains exact cleanup. Exact abort preserves newer
  proposals/leases. Reviewed transactions serialize per account, check freshness
  after awaits and are invalidated by Stop/sign-out/account changes. The dormant
  SDK adapter uses the deployed v2 revision read/activation/revoke contract and
  preserves bigint precision as decimal text; startup/status add no request.
  All 362 Flutter and 398 native tests, analysis, app lint, configured debug build,
  repository validation and isolated physical Keystore restart/late-commit proof
  pass. Both normal apps retain sign-in/pairing and report driver monitoring off;
  all 11,857 Tecno recorder hashes and both receiver vaults are unchanged (Pixel
  has no recorder files). Pixel was restarted without wiping its saved AVD after
  a stale ADB session; USB authorization and device responsiveness are restored.
  Tecno network was reconnected and both read-only pairing reloads pass.
  Both hosted enable digests freshly match `false`; no new migration, dependency,
  registration, real driver activation, send or trip upload occurred. Reviewed
  activation/sender UI, live hosted cleanup, active recording and reliability
  on two physical devices remain open. Source `a3bde81` has full green CI
  [38926552436](https://github.com/atrx07/Traelyx/actions/runs/38926552436),
  including both APK builds, native suites, server policy and artifact gates.

- M6.8 driver revision prerequisite deployed (2026-10-14): approved migration
  `20261014000000_guardian_driver_revisions.sql` adds one private owner revision
  row and two signed-in owner-only RPCs. Exact revokes invalidate earlier delayed
  activations and preserve newer sessions/deliveries. Legacy v1 becomes
  cleanup-only. All 13 local SQL suites, legacy-session upgrade preservation,
  repository validation and the atomic migration/synthetic rollback bundle pass.
  Full source CI 38603573947 passes for `b301544`. Approved atomic production
  deployment verifies migration history, private control RLS, owner-only RPC
  grants and synthetic rollback, all true. Both enable digests remain `false`.
  No mobile change, alert or trip upload in that deployment. The subsequent
  mobile integration is recorded above; older dormant activation is denied.

- M6.8 driver account teardown (2026-10-14): recipient cleanup failure now
  still attempts driver authority removal. Retained lease IDs enter the encrypted
  revoke journal before account loss/change, expiry, reboot or clock rollback
  erasure, including background outbox recovery. Explicit sign-out stops the
  driver and confirms exact pending server revokes before recipient cleanup/Auth
  removal; unconfirmed cleanup retains Auth for retry. Account races cannot sign
  out a new owner. All 351 Flutter and 394 native tests, analysis, app lint,
  configured debug build and isolated physical owner-loss Keystore proof pass.
  All 11,857 recorder hashes and both receiver vaults are unchanged; normal apps
  open with saved sign-ins, driver authority absent. No migration, dependency,
  send or enable change.
  Hosted driver revoke, uncommitted activation cleanup, replacement conflicts,
  reviewed activation/sender and active physical recording remain gates.
  Prior durable-stop commit `1647f3f` has green full source CI 38427561887.

- M6.8 driver stop retries (2026-10-13): a separate encrypted no-backup journal
  preserves exact owner/activation stop tickets before local authority erasure.
  Only a confirmed same-owner server revoke clears a ticket; reviewed activation
  retries outstanding stops first. Full/corrupt journal health denies activation.
  Local Stop does not wait for unrelated recipient cleanup over the network.
  All 348 Flutter and 387 app native tests, analysis, app lint and configured debug build
  pass. The isolated physical Keystore stop/journal proof passes; all 11,857
  recorder hashes and the real recipient vault remain unchanged, driver authority
  absent. Pixel update preserves its receiver vault. Driver UI, account-loss
  cleanup, hosted revoke and active recording remain unverified; sending stays
  disabled. The preceding stop prerequisite `5dd2d5c` has green CI 38424057362.
  On 2026-10-13 Pixel restarted with saved sign-in; both devices remain paired
  and locally registered, with no recorder service. Tecno Wi-Fi was restored
  from off and its hosted reload succeeds. Both Guardian enable digests are false.

- Second-account setup (2026-10-12): the maintainer selected the existing
  Pixel_10 emulator after Redmi Note 9 rejected USB install/input and required
  Xiaomi account/SIM checks for its extra developer settings. Pixel_10 boots on
  API 37 with Google Play services and accepts ADB input. The existing tested,
  account-configured recipient-pilot APK installs and opens Account normally;
  no recorder service or driver vault exists. The maintainer completed an email
  link on Pixel; both accounts were confirmed signed in and different without
  recording their addresses. Pixel's profile was saved privately with zero queued
  changes. A single-use invite was accepted on Pixel and confirmed on Tecno;
  both screens showed the paired state with only possible-crash preference on,
  and location, speed and trip history off. Play Store sign-in does not
  authenticate Traelyx; Google OAuth is not implemented. The first Pixel notice
  registration review failed because Android notifications were disabled. The
  Guardian flow now requests that OS permission after explicit review and stops
  before token acquisition on denial. All 341 Flutter tests, analysis,
  repository validation and a configured debug build pass. A data-preserving
  Pixel update prompted the maintainer to allow notifications. Traelyx reports
  local registration, and a read-only hosted aggregate shows two device rows,
  both unexpired. Both devices still show the paired state after an explicit
  reload. Both production enable secret digests match SHA-256 of `false`; no
  alert was sent in this setup. Emulator
  results do not replace required physical-device reliability checks.

- Local Guardian driver-status UI passes its bounded validation
  (2026-10-11). An explicit account-checked local query returns only state/expiry,
  distinguishing fresh consent, recorded-trip calibration/evaluation, restored
  consent requiring reactivation and unavailable evidence. The screen displays a
  last-check time and clears on background/account change; it does not activate,
  poll, refresh Auth or send. The dormant consent review explains process-death
  reactivation. Six new Flutter and four native regressions, all 340 Flutter tests,
  all 375 app native tests plus dependency suites, analysis, app lint and configured
  debug build pass. Physical inactive check/clear and saved sign-in pass; all
  11,857 recorder hashes and recipient vault remain unchanged, driver vault absent.
  Full source CI 38135386431 passes for `dae26e7`. Active device states, consent/cancellation/sender and
  two-phone gates remain; production functions stay disabled.

- Native recorder/Guardian sidecar bounded integration passes (2026-10-11).
  Raw-writer acceptance precedes offer-only evaluation; owner/lease/handle checks
  gate atomic encrypted cooldown/event insertion. Unknown or restored-only
  authority is inert; full process death requires fresh activation (ADR-0029).
  Failure and stop isolate Guardian from raw recording, with no sender/UI caller.
  Fourteen new integration regressions and all 371 native tests pass without skips;
  Android lint, configured debug build and repository validation pass. Physical
  data-preserving update opens signed in, keeps all 11,857 recorder file hashes and
  encrypted recipient vault unchanged, and creates no driver vault. Full source CI
  38133415539 passes for `98f9a49`; active recording/performance,
  consent/cancellation/sender and two-phone gates remain. No schema, sampling,
  scoring version, dependency, permission or production enable change.

- Disconnect after queuing passes (2026-10-11 local), fixture 901–905: one
  provider acceptance while offline, audited guarded disconnect to closed/revision
  2, then callback/receipt response rejected after reconnection. Vault unchanged,
  zero notices and no received acknowledgement. Both functions disabled, worker
  retired (digest/old 401/local deletion), network restored to 1/0/0, approved
  marker cleanup and final counts 0/1/1/0/0 pass. Worker setup before staging
  preserved the two-minute future start and >300-second launch headroom. No
  runtime/schema/dependency or trip upload change. Next: recorder/activation
  integration, then two-phone and remaining reliability/completion gates.

- Server expiry after queuing passes (2026-10-11 local), fixture 881–885:
  one provider acceptance while offline, guarded synthetic event expiry, then
  callback/receipt response rejected after reconnection. No receipt recorded,
  unchanged encrypted vault and zero notices. Both flags false, worker retired
  (digest/old 401/local deletion), network baseline 1/0/0 restored, approved
  marker cleanup and final counts 0/1/1/0/0 pass. Real registration/profile/trips
  remain intact. This proves server expiry rejection, not natural FCM TTL expiry
  or long-outage/Doze behavior. Disconnect attempt 891–895 stopped before enabling
  or sending: setup consumed the future-start/headroom budget. Zero attempts,
  flags false, retired worker/old 401/local deletion and approved cleanup pass.
  Replacement 901–905 subsequently passed and closed as recorded above.

- Actual duplicate suppression passes (2026-10-11 local), fixture 871–875:
  two provider acceptances/receipts, first notice tap to unloaded Guardian and
  background-only restart; second callback/receipt refuses the durable claim,
  preserves the encrypted vault hash and creates no notice. Hosted attempts=2.
  Both flags false, worker retired (digest/old 401/local deletion), USB wake 0,
  approved marker cleanup and final counts 0/1/1/0/0 pass. Real registration,
  profile/sign-in/trips remain intact. The delayed-start six-minute lease and
  >300-second launch headroom checks passed; source CI 38068318083 is green.
  Expiry subsequently passed under its separate review; disconnect, recorder and
  two-phone gates remain.

Earlier duplicate attempts below are superseded by this completed live proof.

- Pair 861–865 is closed (2026-10-11 local): first callback/receipt/claim/notice,
  tap and background restart pass. An automatic approval check stalled 90 seconds
  after enable verification was requested; only 167.8 seconds remained when the
  first phase ended. The unchanged 165-second send/shutdown reserve cut the gate
  to about three seconds. No requeue or duplicate invocation occurred; hosted
  attempts=1. Both flags false, worker retired (digest/old 401/local deletion),
  USB wake 0, approved cleanup and final counts 0/1/1/0/0 pass. Review a future
  start and fresh launch headroom for the replacement; duplicate remains pending.

- Pair 851–855 passed the first callback/receipt/claim/notice, tap to unloaded
  Guardian and background restart. Guarded requeue passed, but its local signal
  arrived about 68 seconds into a 45-second wait. Hosted attempts remain one;
  no duplicate invocation occurred. Both flags false, worker retired
  (digest/401/local deletion), USB wake 0 and approved marker cleanup pass;
  final counts 0/1/1/0/0. Operator handoff now defaults to 45 seconds with an
  explicit maximum of 90, shortened by unchanged event/send/shutdown budgets.
  All 51 PowerShell and twelve phone/probe checks pass; full source CI 38068318083
  (`ee81423`) passes all jobs, including both APK builds.
  Actual duplicate suppression remains unverified.

- Synthetic pair 841–845 stopped before job creation/send: the prepared launch
  wrapper reparsed PowerShell JSON UTC date objects through local text, making
  valid deadlines appear expired. Hosted attempts=0; both flags false, worker
  retired (digest/401/local deletion), approved cleanup returns true/true/true/1.
  Final counts are 0/1/1/0/0; USB wake remains 0. The versioned operator now accepts
  strict `-ContextPath` input preserving UTC and precision; 37 PowerShell checks
  and twelve phone/probe tests pass. Full repair CI 38065895016 (`17d7fb7`) passes
  all jobs, including both APK builds. Review a fresh bounded pair next.

- On 2026-10-10, recovery of interrupted 831–835 found both test flags still true
  after a usage-limit rejection prevented dispatch launch. The six-minute window
  was not enforced: flags were true 20h53m54s, then closed at 13:44:13 UTC.
  Hosted attempts=0/unclaimed/expired, worker retirement at 13:45:55
  (digest/401/local deletion), approved fixture cleanup and final counts
  0/1/1/0/0 pass. USB wake remains 0; real registration/profile/trips are retained.
  Automatic finite-window enforcement is now implemented in source, with six
  new regressions: all 35 Node/Deno function tests, lint/type checks, twelve
  operator tests, 23 PowerShell checks and both deployment-bundle tests pass.
  Full source CI 38058389131 (`09089ac`) passes every job, including app/native
  checks and both APK builds. Reviewed disabled deployment of both tested bundles
  completed on 2026-10-10; hosted code matches, legacy JWT settings remain off,
  hosted expiry proof passed: a three-minute window ending 14:56:21.191 UTC gave
  both malformed probes 400 while active, then capability/dispatch 503 after
  expiry with both flags still true. Flags are restored false, the test worker
  is retired (digest/old 401/local deletion) and the retained window is expired.
  No send, fixture, registration or app change occurred. Actual duplicate FCM
  remains unverified; review a fresh bounded pair next.
  See `docs/issues/2026-10-10_guardian-processing-window-overrun.md`.

- The reviewed bridge pair 821–825 expired before enable approval was received
  on 2026-10-09. Hosted checks confirm pending/attempts=0/unclaimed; no enable,
  requeue, send or bridge Run occurred. Both flags remain false. Worker retired
  at 16:37:37 UTC with matching digest/old-value 401/local deletion verified.
  Approved marker cleanup passes; final hosted counts 0/1/1/0/0 retain the real
  registration. USB wake setting remains 0. Actual duplicate suppression remains
  unverified. Prepare the next review before starting its short-lived fixture;
  stage only after approval, then validate lifetime and apply the approved enable.

- The corrected pair 811–815 on 2026-10-09 passes the complete first operator
  phase: callback/receipt/claim/post, actual notice tap to unloaded Guardian,
  durable vault baseline and background process restart without force-stop.
  One guarded requeue passed, but the second send was refused before invocation
  because operator latency exhausted the existing buffers. Hosted attempts=1;
  no second send occurred. Both flags closed at 15:38:30 UTC after enabling at
  15:33:25. Worker retirement at 15:46:58 passes digest/old-value 401/local deletion.
  Approved marker cleanup passes; final counts 0/1/1/0/0 retain the real device.
  Physical read-only preflight passes, recorder is inactive and USB wake setting
  is restored to 0. A bounded PowerShell pair operator now waits for a verified
  browser requeue signal and immediately runs the second phase; 23 local gate
  checks and all twelve existing operator tests pass. Full source CI 37956582373
  (`223cc48`) passes every job, including app/native tests and both APK builds.
  Its live pair remains pending. App/server behavior and lifetime limits are unchanged.

- The approved batched pair 801–805 sent only its first message on 2026-10-09.
  Provider acceptance, fixed positive receiver stages, one Android notice and
  hosted attempts=1/device_received pass. The operator phase aborted; both flags
  closed at 14:52:35 UTC after enabling at 14:50:48. No requeue/second send occurred.
  Worker retired at 14:55:42 with digest/401/local deletion verified. A confirmed
  operator parser defect rejected Windows CRLF notification output; normalization
  plus CRLF regressions and fixed failure codes pass twelve operator tests and
  syntax. The corrected parser reads the actual notice; a later full helper
  attempt remained unverified because its trace observations were unavailable.
  Manual tap of the existing notice after closure opens unloaded Guardian.
  Approved marker-checked cleanup passes with final hosted counts 0/1/1/0/0;
  the real registration remains unexpired and zero synthetic notices remain.
  Real profile/trips remain intact. Full source CI 37949413443 (`77dd2c1`) passes
  every job, including all app/native checks and both APK builds. A fresh separate
  local operator-tag probe confirms Node/ADB timestamp observation. No app/server
  runtime or security policy changed. The subsequently approved 811–815 pair is
  closed as recorded above.

- The traced duplicate pair 791–795 sent only its first message on 2026-10-08.
  Callback/receipt/claim/post, one notice and actual tap to unloaded Guardian pass.
  The guarded requeue refused with insufficient remaining event lifetime; no
  second send or lifetime extension occurred. Both flags closed at 16:49:18 UTC.
  Worker rotation at 16:57:02 was verified on 2026-10-09 (changed digest, old-value
  401, local deletion). Approved marker-checked cleanup passes; final hosted counts
  are 0 sessions/1 device/1 unexpired device/0 events/0 deliveries. Actual duplicate
  suppression remains unverified. A bounded operator-only phone helper batches
  first-notice observation/tap/background restart and duplicate observation;
  twelve operator tests, syntax and physical read-only preflight pass. Live helper
  phases require a fresh reviewed pair. It changes no app/server behavior.
  Full source CI 37944918981 (`16cf9a5`) passes all jobs, including twelve SQL
  suites, app/native checks and debug/release builds before the Windows parser
  repair. Fresh 801–805 copies reverse-verify as UUID-only substitutions.
  See `docs/reference/GUARDIAN_REJECTION_CHECK.md` for the sequence and limits.

- The reviewed single diagnostic message 781–785 passes on 2026-10-08: fixed debug
  stages confirm callback/receipt/claim/post attempt, Android has one notice,
  encrypted vault changes and hosted receipt is one attempt/not viewed. Actual
  notice tap opens signed-in Guardian and leaves zero notice records. Both flags
  are false, disabled probes pass, worker retired/old-value 401/local deletion
  verified. Approved marker-checked cleanup passes all three absence checks with
  the real device retained; registration/consent marker/network 1/0/0/no-recorder
  checks pass; final hosted counts are 0/1/1/0/0.
  Earlier missing notice did not reproduce; no cause or permanent fix is claimed.
  See `docs/reference/GUARDIAN_REJECTION_CHECK.md`; no second phone needed yet.

- The replacement duplicate fixture 771–775 received its first message, but two
  Android checks found no active notice and the encrypted claim vault was unchanged.
  Permission/channel checks did not show a block. Root cause is unconfirmed;
  no requeue or second send occurred. Both functions closed within the reviewed
  six-minute window. On 2026-10-08 worker retirement/401/local deletion and approved
  synthetic cleanup passed, with final 0/1/1/0/0. Data-free debug receiver stage
  tracing is implemented to identify the stopping gate; 357 native tests, Android
  lint and configured debug build pass. Data-preserving startup opens signed-in
  Guardian with encrypted registration unchanged, no crash/receiver callback and
  details unloaded; full source CI 37803704159 (`4aecd2e`) passes every job,
  including twelve SQL suites, Flutter/native checks and debug/release builds.
  It changes no receipt bounds, authorization
  or durable claim decisions and is inert in non-debuggable builds. Actual duplicate,
  expiry/disconnect, recorder and two-phone gates remain unverified.

- The reviewed duplicate window sent only its first message on 2026-10-07:
  one provider acceptance/receipt and actual generic-notice tap to unloaded
  Guardian passed, with attempts=1/device_received (not viewed). The event expired
  before requeue; no second send or lifetime extension occurred. Actual duplicate
  suppression remains unverified. Both functions are false, disabled probes pass,
  worker is retired/old value rejects with 401/local file deleted, and synthetic
  cleanup passes with final counts 0/1/1/0/0. Fresh phone checks confirm network
  1/0/0, no recorder, retained registration and unchanged encrypted vault hash.
  Review a fresh-ID, contiguous two-send window within the existing event lifetime;
  preserve durable claims. See `docs/reference/GUARDIAN_REJECTION_CHECK.md`.

- The next M6.8 duplicate/expiry/disconnect window is prepared in
  `docs/reference/GUARDIAN_REJECTION_CHECK.md`, with at most four synthetic sends
  proposed. Three exact-marker SQL controls and a disposable PostgreSQL wrapper
  cover requeue history/refusals, denied expired/disconnected receipts, audit and
  retained receiver authority. Corrected full CI 37646111095 (`6734a3b`) passes
  all jobs and twelve SQL suites. Nine ignored copies reverse-verify as UUID-only changes,
  and the offline hold/restore helper parses without execution. The first duplicate
  phase is recorded above; no expiry/disconnect control or network change ran.
  Review the fresh duplicate pair first; expiry/disconnect
  need separate review and reliable callback evidence. Second phone not needed.

- Reviewed locked-phone and short offline-recovery FCM checks passed on
  2026-10-07: one send per case, normal one-attempt receipt, actual generic notice
  tap to unloaded Guardian and no detail-view acknowledgement. Lock settings hid
  copy until unlock. An initial offline guard aborted before dispatch; settings
  restored, hosted attempts stayed zero, and the corrected bounded-disconnect
  check subsequently passed with a fresh synthetic fixture. Wi-Fi/data/airplane
  settings are restored to 1/0/0. Both functions are disabled; the worker is
  retired, old value rejects with 401 and its local file is deleted. Locked
  and offline cleanup pass with final hosted counts 0/1/1/0/0. Fresh phone state
  checks confirm authorized/unlocked, retained sign-in/registration and no recorder.
  See `docs/reference/GUARDIAN_RECEIVER_CHECK.md`. No runtime/schema update,
  personal telemetry or Google key change. Further receiver/recorder/two-phone
  gates remain; M6.8 is in progress.

- The approved cold-process FCM window passed on 2026-10-06. Traelyx's process
  was absent and the package not force-stopped immediately before the sole
  dispatch; one provider acceptance, hosted receipt, generic notice and actual
  tap to unloaded Guardian pass. No instrumentation or reopening preceded
  receipt; the callback started the process. Both flags were false again at
  16:07:27 UTC. Disabled probes, worker retirement/401, local-file deletion and
  marker-checked cleanup pass; final counts 0/1/1/0/0 and saved sign-in/device
  preserved. Source is unchanged from green CI 37484921020. No personal trip
  upload, runtime/schema update or scheduler. See `GUARDIAN_PUSH_CHECK.md`;
  locked/offline/expiry/revocation, duplicate FCM, recorder and two-phone gates
  remain. The second phone is not needed yet.

- The approved first-phone background FCM check passed on 2026-10-06:
  exactly one provider acceptance/attempt, hosted receipt, and one generic
  private notice with durable claim. The maintainer cleared it before tapping
  and explicitly requested one repeat with fresh synthetic IDs. The repeat
  also received once; the actual notification tap opened unloaded Guardian,
  with no detail-view acknowledgement. Both windows closed safely: both
  flags false, synthetic fixtures removed, final counts 0/1/1/0/0, saved
  sign-in/registration intact. Temporary worker values were retired to fresh
  server-only secrets; old values returned 401 and local files were deleted.
  Four Node/352 native tests and full preparation source CI 37484921020
  (`76c02a7`, all eleven SQL suites) pass. No runtime/schema update, personal
  trip upload or scheduler. The initial background check left the process alive;
  the separate cold-process window subsequently passed above. See `GUARDIAN_PUSH_CHECK.md` for
  times, proof and remaining gates; the second phone is not needed yet.

- The approved 2026-10-06 hosted receipt attempt staged successfully but found
  an Android ICU regex initialization failure before HTTPS. Capability was
  restored to false, disabled responses verified and the synthetic fixture
  removed; final counts are 0/1/1/0/0 and dispatch stayed false. The literal-brace
  repair passes all 352 JVM tests, lint, configured build, repository checks and
  the network-free physical Android contract proof after a data-preserving
  update. Full source CI run 37479031254 (`94eadff`) passed, then the approved
  positive receipt and idempotent retry passed through the phone's normal HTTPS
  gateway. Hosted verification confirmed `device_received`; local authority
  was unchanged and Firebase remained inactive. Capability was enabled
  14:39:43–14:40:21 UTC, restored to false and verified. Synthetic cleanup
  preserved the real device; final counts are 0/1/1/0/0. Normal app reopening
  remains signed in. Background FCM/notice/tap subsequently passed above;
  cold-process subsequently passed above; recorder and two-phone gates remain. See
  `docs/issues/2026-10-06_android-guardian-receipt-regex.md`.

- Duplicate-claim source CI runs 37319268272 (`24e6cd7`) and 37319919712 (`92a0430`) passed every job. The maintainer freshly consented to first-phone registration after the data-preserving review-pilot update; the app, encrypted receipt/marker existence and direct hosted count verify 1 device/1 unexpired device. Sessions/events/deliveries remain zero and both enable digests are false. A separate isolated positive-receipt fixture and two-request phone probe are prepared: all ten local PostgreSQL 17 SQL suites plus negative staging/cleanup guards pass, and the probe compiles. The first approved hosted attempt staged successfully but stopped at Android regex initialization; cleanup and disabled-state checks passed. Parser repair and successful hosted retry are tracked above. See `docs/reference/GUARDIAN_RECEIPT_CHECK.md`.

- M6.8 persists notice delivery claims in recipient plaintext v2 under the existing encrypted no-backup key (ADR-0027). It reads v1 registration state without losing authority, retains at most 1,024 IDs without eviction, and claims before display so dismissal or restart cannot recreate a duplicate. Failed display after claim can suppress a notice; device receipt does not mean display. All 351 native tests, Android lint, repository validation and a configured default-off APK pass. The isolated first-phone Keystore proof passes duplicate rejection across vault instances, expiry and cleanup with Firebase inactive and no-backup storage size unchanged. At that initial check, production recipient authority/marker were absent; the fresh registration is recorded above. Background FCM notice/tap subsequently passed as recorded above; cold-process receipt/tap subsequently passed above; two-phone delivery remains unverified, with both functions disabled.

- M6.8's separate capability ingestion/receipt Edge function validates exact minimized requests and routes only to guarded service-role RPCs. Eleven synthetic Deno tests, formatting, lint and entry-point type checks pass; full CI run 36572524947 is green. It is deployed to production with processing disabled and its function-specific legacy JWT gate off. A direct unauthenticated synthetic POST returned 503 `capability_disabled`; no alert or registration was submitted. Enabled hosted denial/receipt checks and background FCM authentication subsequently passed above; native driver consent/recorder integration remains pending.

- M6.8's isolated Edge/FCM dispatch adapter passes 18 synthetic Deno tests, formatting, lint and entry-point type checks; full source CI run 36336437458 passed. The function is deployed with `GUARDIAN_DISPATCH_ENABLED=false` and its own secret gate; hosted unauthorized and disabled calls returned 401 and 503. A dedicated Google sender has only `cloudmessaging.messages.create`. On 2026-10-03 its replacement JSON key was installed as `GUARDIAN_FCM_SERVICE_ACCOUNT`; the hosted secret digest matched the local upload. The local key file was deleted and the project-scoped, Edge-secrets-only Supabase token was revoked after use. The inherited Google key-creation restriction and original organization access were restored and verified. No scheduler or send path is configured; live OAuth/FCM and mobile runtime integration remain untested.

- M6.8 scheduled retry SQL is deployed after approval and green CI run 36334866638 (`85ece8f`). All eight local SQL suites and the exact production rollback-fixture bundle pass: migration recorded, service-role-only execution, private RLS and fixture rollback are all true. At migration deployment, no scheduler, sender credential or push was created; live dispatch and runtime integration remain pending.

- M6.8's native activation coordinator guards delayed server confirmation with account/mount binding, short-lived proposals, bounded lease expiry and fail-closed cleanup. Its foreground bridge serializes vault calls on one process worker and fails closed without a boot count. Flutter Auth binds account changes asynchronously; sign-out waits for local Guardian cleanup and refuses to complete if it fails. Three focused binding tests, all 284 Flutter tests, analysis, native tests, Android lint, a configured debug APK and source CI run 36583140285 pass. A data-preserving physical update and later cold launch kept Auth signed in and the recovered trip in local history; Guardian remained inactive. Account switching, native lease activation, recording and push are still unverified or disconnected.

- The Auth decorator initially hid the concrete Supabase gateway from six optional cloud providers. A delegated client source restores profile/vehicle metadata, summary sync, Social, rankings, Guardian pairing and alert inbox without changing accountless behavior. The provider-graph regression, all 286 Flutter tests, analysis, a configured APK and full CI run 36743035626 pass. A data-preserving phone update completed Guardian's read-only hosted reload while retaining sign-in and local trips. No activation, device registration, alert or trip upload occurred.

- A dormant Flutter activation service now enforces owner binding, a native proposal, exact signed-in server confirmation, bounded expiry and local lease commit in that order. Failures clear local authority and attempt an activation-matched server revoke. Six synthetic flow/bridge tests, all 292 Flutter tests, analysis, a debug APK and full CI run 36747071540 pass. A physical alternate-entrypoint probe now passes production MethodChannel binding, proposal/abort, synthetic commit, active snapshot and disable; the first bridge-proof commit passed full CI run 36858643612. The normal configured APK was restored with sign-in and the recovered trip intact. It has no UI caller or recorder path; hosted activation, device registration and alert sending remain unverified and disabled.

- An isolated Android instrumentation proof now passes on the physical phone using a random encrypted-vault namespace and synthetic confirmation. It verifies native proposal, commit, snapshot and disable with the actual boot clock, then removes the test key/file; app-private storage size remains unchanged. Full CI run 36750081398 passed. This does not test the production MethodChannel, hosted activation, consent or delivery.

- M6.8's dormant explicit driver review requires a forward axis plus rigid-mount, uncertainty and limited-sharing acknowledgements. The activation service rejects missing, stale or future review before contacting native code. Cancel and gating widget tests, all 294 Flutter tests, analysis and a configured debug APK pass. The review has no production caller; no hosted session, device registration or alert was enabled. The expanded physical MethodChannel proof passed full CI run 36859977077.

- M6.8's isolated Android push-envelope parser accepts only the exact data-only version-1 fields and rejects notification content, extra fields and malformed identifiers. The full native unit suite passes. It has no receiver service or runtime caller, and does not register a device or show an alert.

- M6.8's recipient device RPC gateway validates exact account/device/generation identities and bounded private credentials, checks the signed-in owner before and after registration/revocation, and sends no routing secret on revoke. Six focused tests, all 302 Flutter tests, analysis, a configured debug APK and repository validation pass. Explicit sign-out now uses revocation; registration still has no runtime caller, Firebase token or hosted device row.
- M6.8 now has separate dormant native recipient receipt storage: a bounded version-1 account/device/generation record encrypted under its own Android Keystore alias and AES-GCM domain. Seven unit tests, the native app suite, a scoped physical Keystore proof and the existing driver-vault proof pass. The synthetic proof erased its key/file and left private directory sizes unchanged. It has no registration caller; consented registration, receipt and delivery remain pending.
- M6.8's dormant recipient coordinator/bridge now binds local receipt authority to the current Auth owner and erases it on account switch/sign-out or expiry. Flutter sign-out waits for recipient and driver cleanup. Seven native and two Flutter channel tests, full suites, analysis, a configured build, a scoped physical Keystore bridge proof and a production MethodChannel probe pass. The normal app is restored with data preserved and no production recipient registration. Consent, Firebase token lifecycle, guarded server registration/revocation, receipt and delivery remain pending.
- M6.8's dormant Firebase adapter now records an account-free cleanup marker before any token request and retains it until explicit Messaging-token and installation deletion succeeds, including after process restart. Native tests, Android lint, a configured build and scoped Android 14 marker/inert-provider proofs pass. The normal app launches and private storage sizes are unchanged. There is still no opt-in caller or owner-runtime provider cleanup hook; no token, hosted device row or alert was created.
- M6.8's native recipient owner bridge now consults the marker: it preserves a valid same-owner restart, but erases local receipt authority and waits for provider deletion on sign-out, owner switch, expiry or orphaned state. Failed or timed-out deletion denies the new owner. Native tests, Android lint, a configured build and a guarded production-runtime inert-owner proof pass; the data-preserving first-phone update and subsequent normal launch opened with private storage sizes unchanged. There is no opt-in caller or token yet. Unexpected account-loss reconciliation remains a gate before registration.
- M6.8 explicit sign-out now reads only native device/generation status and, when a recipient device exists, requires guarded signed-in server revocation before local provider deletion and Auth release. Offline or malformed status fails closed; local deletion retry does not repeat a confirmed server revoke. Concurrent sign-out and account replacement are guarded. All 311 Flutter tests, analysis and a configured build pass. The data-preserving first-phone update opens normally; no production recipient device exists, so hosted revocation with a real row and physical registered-device sign-out remain untested. Unexpected Auth loss, reviewed opt-in, receiver and delivery still block activation.
- M6.8 has an ID-only native revoke journal in a separate no-backup Keystore domain. It retains at most eight exact server row IDs until confirmed revocation and fails closed on capacity/corruption. Six focused tests, the native suite, Android lint, a configured build and a scoped first-phone Keystore proof pass; the proof removed its key/file and did not initialize Firebase. Native account-change capture is attached below; signed-in same-owner reconciliation remains required before registration. No production device row or token was created.
- M6.8 native recipient owner changes, expiry, explicit disable and receipt replacement now record old device IDs in that encrypted journal before local receipt erasure. A failed journal write blocks the transition and preserves the old receipt/marker for retry. The native suite, Android lint, configured build, repository validator and synthetic first-phone bridge/inert runtime proofs pass; normal startup succeeds and the production journal is absent. Full CI run 37135490530 passed. Reconciliation is attached below; real opt-in remains unavailable.
- M6.8 same-owner reconciliation now reads only bound-owner pending device/generation IDs, calls the signed-in guarded revoke RPC, and removes an exact local ticket only after confirmation. Offline, account-switch and local-confirmation failures retain the ticket. Explicit sign-out erases a server-confirmed receipt without a redundant ticket. All 316 Flutter tests, analysis, native tests, Android lint, repository validation, configured build and scoped first-phone proofs pass; the normal app opens and the production journal is absent. Full CI run 37137200095 passed. No real recipient row or ticket exists, so hosted retry and consented registration remain unverified.
- M6.8's dormant pre-registration bridge now reserves an ID-only revoke ticket before any future token/server attempt. A same-owner retry that finds a matching local receipt revokes its server row before erasing the receipt and running provider cleanup; server/receipt failures retain the ticket and provider deletion failure retains its marker. All 318 Flutter tests, analysis, native tests, Android lint, repository validation, configured APK and scoped first-phone proofs pass; full CI run 37191422357 passed. There is no production caller or token, and hosted registration/retry and delivery remain unverified.
- M6.8 native recipient receipt commits now require an exact pending reservation and an empty local receipt, preventing an unjournaled commit or silent overwrite. Replacement must clean up the old row and use a fresh identity. Native tests, Android lint, a configured build, repository validation, scoped first-phone proofs and full CI run 37192530498 pass. This is dormant on the first phone because no production recipient device exists.
- M6.8 has a dormant, consent-gated recipient registration transaction that serializes same-owner rebinding, rechecks consent before reservation, reserves IDs before an injected token request, checks Auth around each asynchronous step, registers the guarded server row, commits the local encrypted receipt and clears the ticket only afterward. Token and receipt waits are bounded. Failure attempts server/local/provider cleanup; uncertain cleanup remains retryable. All 327 Flutter tests, analysis, repository validation, a configured APK and the data-preserving first-phone inert startup check pass; full CI run 37195623057 passed. No production UI caller is connected, so no real token or row exists.
- M6.8's dormant native token adapter now checks an exact bound-owner revoke ticket before and after the marked Firebase callback. Late owner changes, mismatched consent, malformed tokens, duplicate callbacks and unreserved calls fail closed. All 328 Flutter tests, analysis, native tests, Android lint, repository validation, a configured APK, scoped first-phone token-free denial/startup proof and full CI run 37197100176 pass. No real token was requested.
- M6.8 now has a foreground recipient phone-status, reviewed opt-in and server-first withdrawal UI. Normal builds keep opt-in paused until hosted registration/withdrawal checks pass. The first-phone review was opened and cancelled, then a default-off build was update-installed without data clearing; the app opens, the paused state is visible, and no production revoke ticket exists. All 332 Flutter tests, analysis, formatting, repository validation, a configured APK and full CI run 37215132816 pass. No real token or recipient row was created.
- The rollback-only synthetic recipient registration/retry/withdrawal fixture passed full CI run 37216038800. The maintainer reported all three hosted final checks true with no error; browser control prevented direct observation. Synthetic rows were rolled back. An explicitly configured debug-only pilot flag exposes the separate recipient review; normal and release builds remain paused. All 332 Flutter tests, focused recipient tests, analysis, repository validation, the configured pilot APK and full CI run 37217322365 (`89a5b91`) pass. On the data-preserving first-phone update, the maintainer completed both acknowledgements, the app reported registration, an encrypted local receipt existed, and the maintainer's read-only hosted count was 1 device/1 unexpired. After explicit withdrawal, the app reported removal, the local receipt and provider cleanup marker were absent, and the hosted count was reported as 0/0. The hosted counts were not independently observed. No push, alert or trip upload occurred; no device registration remains.
- M6.8 now has a dormant native incoming-push preflight that combines the strict data-only envelope parser with the provider cleanup marker and encrypted local receipt. It rejects missing, revoked, expired, mismatched and corrupt authority before producing a transient redacted receipt request. This is not a server permission check or notification path. Focused and full native tests, Android lint and a configured default-off APK build pass. The first phone was not updated for this dormant change; no message, receipt or notification ran.
- M6.8's Android data-message receiver now calls the guarded capability receipt endpoint through bounded no-redirect HTTPS, requires an exact positive response and rechecks local registration before posting generic private notification text. Five focused and full native tests, Android lint, repository validation and a configured default-off APK build pass; full CI run 37310628396 (`470779b`) passed every job. The data-preserving first-phone update opens normally and its withdrawn recipient receipt/marker remain absent. Recovered browser control independently confirmed 0 hosted device rows/0 unexpired rows without reading tokens or row identities. Both Edge functions remain disabled; actual FCM arrival, positive receipt, notification display, cold-process callback and two-phone delivery are unverified. Firebase may display notification-type payloads in the background without entering the app callback, so the data-only sender contract remains critical.
- M6.8 generic notice navigation now uses a fixed data-free URI to open Guardian in cold and warm configured app sessions. Extra URI fields are rejected; navigation does not reload alerts or acknowledge a view, and the existing sign-in/current-permission gates remain. Notifications use full delivery ID tags to avoid hash collisions. All 334 Flutter tests, navigation regressions, analysis, native unit tests, Android lint and the configured default-off APK pass; full CI run 37313495995 (`b6effe3`) passed every job. A data-preserving first-phone update passed cold/warm link ingress with sign-in preserved and the withdrawn recipient receipt/marker absent. Actual FCM callback, notification display/tap and hosted positive receipt remain untested.
- The separately approved capability-only denial-test window passed on 2026-10-05: GET 405, wrong media type 415, missing/extra/oversized contracts 400, and unknown synthetic receipt/ingest capabilities 401. The enable flag was true from 13:15:08 to 13:16:09 UTC, then restored to explicit false with its hosted digest verified; every POST again returned 503. Direct aggregate counts before and after were 0 driver sessions/devices/events/deliveries. No live credential, accepted event, registration or push was used. Both Guardian functions remain disabled; positive receipt/delivery and recorder integration remain pending.

- M6.8 now includes a foreground Guardian alert inbox using the deployed guarded list/view APIs. Opening rechecks permission; cached details clear on background, expiry and account change. Provider acceptance, device receipt and opening are distinct. Twenty Guardian tests, analysis and the configured debug build pass, including a 20-second timeout and late-response rejection. Physical screen and hosted empty reload pass after restoring phone connectivity. Actual push delivery remains pending; no alert registration or sending is enabled by this change.

- Product direction defined.
- Product/repository/Flutter identity and Android namespace/application ID resolved: `Traelyx`, `traelyx`, and `io.github.atrx07.traelyx`.
- Initial governance/reference pack created.
- Main-first atomic commit/push discipline and public README roadmap tracking established.
- M0 execution plan completed and archived.
- M1 execution plan completed and archived after all six authorized substeps passed their required gates.
- Flutter Android repository scaffold created with the canonical application identity and a launchable bootstrap screen.
- Flutter 3.44.9/Dart 3.12.2, Android SDK 36.1, Gradle 9.1.0, Android Gradle Plugin 9.0.1, Kotlin 2.3.20, and JDK/JVM targets validated as the bootstrap baseline.
- GitHub Actions pins Flutter 3.44.9 instead of floating on the latest `stable`, preventing unrelated SDK migrations and transitive lockfile drift from violating generated-source reproducibility.
- Strict Dart analysis, Flutter widget testing, Kotlin unit testing, and repository JSON/YAML/secret validation commands established.
- GitHub Actions passes generated-source, format, analysis, Flutter/Kotlin tests, repository validation, debug/release builds, size reporting, and artifact upload on `main`.
- The accountless bootstrap app launches on a physical Android 14 device with Riverpod/`go_router` boundaries, provisional centralized theme tokens, and an honest local-foundation state.
- Drift schema version 1 defines vehicles, trips, chunk indexes, events, scores, driver baselines, sync queue, and non-secret settings with relational constraints validated locally and in CI.
- A committed Drift schema-v1 snapshot, generated verifier, and file-backed upgrade fixtures validate fresh/current databases and the exact settings-only development bootstrap shape locally and in CI. Unknown version-1 shapes fail visibly instead of being repaired implicitly.
- The stable Flutter/Kotlin recorder bridge v1 reports `bridge_ready`, exposes typed pull-based lifecycle/GNSS/IMU/buffer status and idempotent start/stop/recover commands, and reports `recordingAvailable=true` only when precise location and GPS are ready.
- A provider-neutral map contract and dependency-free offline route canvas exist without selecting a tile SDK, endpoint, or network dependency.
- Dark-first semantic color, typography, spacing, radii, and reduced-motion-aware timing primitives are centralized and validated locally and in CI.
- Trips owns the M5.2 newest-first local history/result experience, DNA owns the M5.3 local profile/signature experience, Social retains a directly routable responsive skeleton, You exposes diagnostics, and Drive owns the M5.1 ready/live recorder experience.
- Typed non-secret settings persist through the existing Drift schema with defaults, reactive reads, explicit corruption failures, and Riverpod injection boundaries, validated locally and in CI.
- Secret storage is separated behind a replaceable interface whose default implementation fails closed instead of falling back to insecure persistence or logs, validated locally and in CI.
- A deep-link-safe Developer / Diagnostics screen reports allowlisted app/build metadata, schema version, recorder capability state, and aggregate storage bytes without exposing routes, raw samples, filenames, device identifiers, credentials, or API keys, validated locally, on-device, and in CI.
- The current debug APK update-installs and cold-launches on the Android 14 Tecno LH8n with existing app data preserved and no startup, Flutter, or database errors.
- M2.1 provides a versioned native recorder state machine, atomic app-private active-trip recovery metadata, idempotent start/stop/query behavior, and a low-distraction ongoing foreground-service notification.
- The M2.1 lifecycle survives activity recreation, service recreation into an explicit recovered state, app backgrounding, and a short screen-off interval on the physical Android 14 Tecno LH8n, then stops and removes its notification cleanly.
- M2.2 provides native GPS-provider acquisition on a dedicated callback thread with raw schema version 1, platform monotonic/wall timestamps, SI units, explicit optional fields, auditable quality flags, and privacy-safe health counters.
- The M2.2 physical proof acquired real GPS fixes before and after explicit service recovery on the Android 14 Tecno LH8n, preserved required timestamp/accuracy metadata, and stopped GNSS callbacks with the recorder lifecycle without printing or uploading coordinates.
- M2.3 provides calibrated hardware accelerometer and gyroscope acquisition on a dedicated callback thread with raw IMU schema version 1, Android monotonic timestamps, device-frame axes, SI units, accuracy status, auditable dropout/clock flags, requested hardware FIFO batching, and vector-free health counters.
- The M2.3 physical proof acquired both motion streams before and after explicit service recovery on the Android 14 Tecno LH8n, preserved timestamp/accuracy/configuration evidence, and stopped both listeners with the recorder lifecycle without printing or uploading raw vectors.
- M2.4 provides bounded asynchronous native persistence for accepted GNSS/IMU evidence using self-describing encoding version 1, platform DEFLATE, SHA-256, completion markers, app-private no-backup storage, and Android atomic replacement; invalid capacity/time/order/write states fail visibly.
- M2.4 recovery verifies and isolates corrupt/truncated/orphaned files, continues after the highest observed sequence and valid elapsed boundary, exposes aggregate privacy-safe health, and leaves Drift schema version 1 unchanged. The deterministic synthetic baseline measured approximately 14.57 MiB/hour, without setting a retention default.
- M2.6 physical validation exposed a continuous-stream M2.4 batching regression. Horizon-cleared samples now stage into the existing one-second/256-sample output bound separately from the 1,024-entry reorder heap; native regression tests and a 20-second Tecno retry verified 21 active chunks and 27 after Stop flush instead of one file per sample.
- The M2.4 physical proof persisted and verified real GNSS and dual-IMU chunks before and after explicit service recovery on the Android 14 Tecno LH8n, preserved catalog/sequence continuity through activity/background/short-screen-off transitions, and cleaned all proof data and temporary permissions.
- M2.5 maps native lifecycle and aggregate health into immutable Dart models without crossing coordinates, vectors, raw sample timestamps, precise fix values, paths, or device identifiers. Native dispatch and Dart channel/provider boundaries are independently testable.
- The M2.5 physical proof exercised bridge start/status/recover/stop with real GNSS, dual IMU, durable chunks, service recovery, backgrounding, and a short screen-off interval; normal Flutter launch then displayed `Recorder bridge_ready` through the real MethodChannel. Cleanup left zero recorder services/proof files and denied temporary permissions.
- M2.6 provides a versioned permission-readiness contract, explicit fine+coarse while-in-use location and Android 13+ notification requests, approximate/denied/GPS-disabled settings recovery, resume refresh, and large Drive Start/Stop controls without auto-prompting or background-location access.
- The M2.6 Tecno proof traversed denied → contextual system dialogs → ready → recording → stopped through the real Flutter/MethodChannel UI, then passed native GNSS/dual-IMU/chunk recovery, background, and short screen-off checks. Cleanup left no service, recovery metadata, proof trips, test APK, or temporary grants.
- M2.7 adds an atomic native pending-finalization handoff, strict privacy-safe finalization bridge payloads, and an idempotent Drift schema-v1 transaction that writes one accountless trip plus its complete verified chunk index before native acknowledgement.
- Recovered, incomplete, corrupt, orphaned, misordered, and recorder-error outcomes remain explicit through versioned completion/recovery/integrity/quality fields; raw telemetry and absolute private paths do not cross the bridge.
- The M2.7 Tecno proof passed real GNSS/dual-IMU capture, activity/service recovery, background and short screen-off survival, verified offline recording, GNSS loss/restoration, force-stop/cold-relaunch recovery, UI Stop finalization, and an exact-UUID Drift check of 577 indexed chunks. Cleanup restored original connectivity, denied permissions, asleep screen state, zero services/test packages, and removed only the proof UUID.
- M2.8 now provides a deterministic version-1 `.tripdebug` archive, explicit Android document export, native self-inspection, strict Dart/UI orchestration, and an independent aggregate-only host inspector. Exports are `precise_private`, contain the original verified chunks, require explicit destination selection, and perform no network access.
- Android's standard `android_metadata` table is now excluded from Traelyx schema-shape comparison without being altered; arbitrary unknown application tables still fail closed. Stop waits beyond the native writer ceiling, refreshes status on failure, and startup export discovery waits for pending finalization reconciliation.
- A recovered pocket-carried motorcycle recording verified 15m42.2s, 1,482 ordered chunks, 941 GNSS, 189,149 accelerometer, and 189,140 gyroscope samples with a 1.573s maximum GNSS gap, 14.9ms maximum IMU gap, and verified archive hashes/counts. This is diagnostic recovery evidence, not the formal M2.8 field proof; its private exports and all Traelyx app data were explicitly removed afterward.
- The clean M2.8 Tecno rehearsal passed UI Start, locked/background persistence, Stop/finalization, isolated export, device/host hash equality, independent inspection, and scoped cleanup with 138 verified chunks and continuous dual-IMU evidence.
- The first formal 41m08.2s pocket-carried motorcycle attempt finalized and indexed 3,615 intact chunks containing 1,788 GNSS, 427,510 accelerometer, and 495,956 gyroscope samples. Exact archive hashes matched and no checksum, sequence, corruption, or adjacent-stream discontinuity failure occurred; the maintainer observed a coarse battery change from 40% to 38%.
- M2.8 inspection now includes leading/trailing channel coverage instead of only adjacent-sample gaps. Live Drive status polls aggregate recorder health, waits for actual GPS and both motion streams before claiming readiness, and propagates persistent Android unreliable-motion accuracy without treating one transient sample as a permanent warning.
- The corrected APK preserves the formal ride during update-install and has device-validated both readiness paths: a separate 47-second obstructed-position test stayed visibly in `finding GPS`, while an exposed-sky 109.3-second rehearsal acquired its first fix after 54.2 seconds and transitioned truthfully to active recording. The latter finalized/indexed 151 chunks and exported a verified archive with 55 GNSS, 16,413 accelerometer, and 21,961 gyroscope samples; device/host hashes matched and no recorder service remained.
- The accepted M2.8 first-fix-confirmed repeat recorded 39m17.1s of a pocket-carried, approximately 99%-locked motorcycle trip and finalized/indexed 3,689 ordered chunks containing 2,322 GNSS, 469,953 accelerometer, and 469,942 gyroscope samples. GNSS began at T+35.2s, before reported movement at approximately T+3m12s; the largest subsequent adjacent GNSS gap was 1.312s and the largest adjacent dual-IMU gap was 14.9ms. The 19,960,737-byte private archive passed strict independent inspection and exact phone/host SHA-256 equality with no corruption, sequence, count, or unexplained timeline failure.
- M3.1 adds a pure native-Kotlin raw trip decoder over chunk encoding/schema version 1. It accepts unordered chunk input but reconstructs sequence order and fails closed on empty/corrupt evidence, mixed trip/contracts, sequence gaps, overlapping bounds, record reordering/duplicates, or non-increasing per-channel trip time.
- M3.1 analysis timeline version 1 defaults to a 10 ms monotonic cadence and a 50 ms maximum IMU interpolation gap. It preserves exact/bracketing trip and source timestamps, status and raw flags; reports explicit missing reasons; refuses extrapolation or interpolation across dropout/clock-discontinuity evidence; keeps GNSS sparse and original for M3.2; and exposes repeatable lazy frame iteration.
- M3.2 adds a pure native-Kotlin GNSS sanity filter version 1. Every original fix receives an auditable decision and evidence; low accuracy, clock discontinuity, gaps, impossible jumps, stationary jitter, unresolved within-accuracy motion, and mock-location signals remain explicit instead of being silently discarded.
- M3.2 distance accumulation separates accuracy-resolved distance from plausible source-speed-supported distance within overlapping accuracy radii. Defaults are snapshotted at 50 m maximum horizontal accuracy, 5 s maximum segment gap, 100 m/s maximum plausible speed, and 0.75 m/s stationary threshold; raw GNSS remains unchanged.
- M3.3 adds bounded-memory stationary IMU calibration version 1 over the aligned native timeline. Its versioned defaults select the quietest qualifying two-second window using explicit gravity, angular-rate, and per-axis stability gates; missing, discontinuous, moving, unstable, or too-short evidence produces auditable diagnostics instead of fabricated calibration.
- M3.3 exposes calibrated, calibrated-degraded, and insufficient-evidence state while preserving Android accuracy, raw quality flags, and interpolation counts. It estimates zero-rate gyroscope bias and only the accelerometer bias component observable parallel to the selected gravity vector; it does not rewrite raw samples or claim a full three-axis accelerometer correction from one orientation.
- M3.4 fixes version-1 coordinate conventions as unchanged Android device axes, right-handed vehicle forward-left-up, and right-handed world ENU. Orthonormal positive-determinant transforms remain native and versioned, preserve source calibration/course times, and require an explicit device-frame mount-forward hint instead of assuming phone-top-forward.
- M3.4 keeps observability honest: stationary gravity resolves tilt but not geographic yaw; later non-overlapping gravity-direction change can invalidate the reference; and vehicle-to-world output requires recent, sufficiently fast, bearing-accurate M3.2 GNSS course evidence. Missing, stale, future, implausible, mock, degraded, mismatched, and unsupported states remain explicit.
- M3.5 adds a pure native-Kotlin derived-channel pipeline version 1 over matching M3.1–M3.4 evidence. It produces lazy, repeatable filtered vehicle acceleration, jerk, yaw, speed, heading-rate, and hysteretic movement state while resetting dependent filters across gaps, rejected GNSS evidence, and context changes.
- M3.5 retains typed missing reasons and structured source, GNSS, calibration, mount, and filter provenance for every channel. Platform speed is preferred; geodesic apparent speed is a degraded fallback only for accuracy-resolved M3.2 distance, and incomplete or mismatched upstream summaries fail closed.
- M3.6 adds a lazy native telemetry-confidence pipeline version 1 with categorical supported/degraded/unavailable/invalidated GNSS, accelerometer, gyroscope, calibration, orientation, source-agreement, device-movement, and clock assessments. It retains typed upstream decisions, flags, accuracies, timestamps, and context evidence rather than emitting a false global percentage.
- M3.6 aggregates explainable eligible/limited/excluded state per derived metric plus a stricter corroborated-vehicle-motion gate. Missing or invalid evidence excludes only dependent metrics, degraded evidence limits them, healthy independent channels remain usable, and yaw/heading disagreement is evidence rather than a safety or integrity verdict.
- M3.7 adds replay telemetry version 1 as a lazy, bounded-memory reduction over exactly synchronized M3.5/M3.6 frames. Its independent 100 ms default display cadence emits exact first/fixed/terminal timestamps and fails closed when cadence is not an integer multiple of analysis time.
- M3.7 preserves each window's representative source provenance, scalar and per-axis vector extrema, available/missing counts and reasons, movement transitions, confidence states, and metric eligibility. Conservative summaries keep brief invalidated, unavailable, limited, or excluded evidence visible instead of smoothing it away.
- M3.8 adds a code-generated telemetry regression corpus version 1 covering stationary, smooth straight, acceleration, braking, left/right corner, pothole, phone-move, GNSS-loss/recovery, and motorcycle-vibration evidence through the complete native raw-to-replay pipeline.
- M3.8 fixture generation is byte-repeatable, uses fixed synthetic timestamps and a non-real coordinate origin, and asserts physical ranges plus typed missingness/confidence/eligibility/replay outcomes. The private Tecno route remains outside Git and logs, and no phone-specific production offset was introduced.
- M4.1 adds a lazy, repeatable native event-taxonomy pipeline version 1 over exact synchronized M3.5/M3.6 analysis evidence. Its ten stable machine IDs cover strong acceleration/braking, abrupt longitudinal transitions, high lateral load left/right, abrupt corner entry/exit, road impact or bump, and explicit phone movement.
- M4.1 snapshots every activation threshold and retains physical measurements/units, source times/provenance, threshold-relative severity, rule evidence, M3 eligibility/component reasons, and M3/M4 versions. Excluded evidence cannot produce a maneuver claim; degraded usable evidence remains explicitly limited, and phone movement requires M3 orientation invalidation rather than an acceleration spike.
- Governed stationary, smooth-straight, motorcycle-vibration, acceleration, braking, left/right corner, pothole, phone-move, and GNSS-loss evidence plus focused synthetic transitions validate intended and non-intended M4.1 classifications through the complete raw-to-event pipeline.
- M4.2 adds lazy, repeatable event-merge version 1 with at most one active accumulator per stable machine ID. Same-type windows at most 250 ms apart merge; sustained acceleration/braking/lateral-load groups require three windows, while transient transitions, impacts, and phone movement remain eligible from one window.
- Accepted events receive deterministic trip/type/version/time-derived IDs and retain earliest start, latest end, strongest threshold-relative peak, physical provenance, unioned rule/quality evidence, and observed metric/component confidence reasons. Any limited source window makes merged confidence limited.
- Sub-threshold sustained groups remain explicit debounced audit decisions rather than silently disappearing. Governed raw-to-merged regressions verify one coherent event for intended positive fixtures and no event for stationary, smooth, GNSS-loss, or motorcycle-vibration baselines.
- M4.3 adds deterministic integrity-rules version 1 over M3.1 decoder validity, M3.2 GNSS decisions, raw GNSS/IMU flags, synchronized M3.5/M3.6 confidence, and accepted M4.2 phone movement. It keeps fixed categorical source, GNSS, IMU, cross-sensor, temporal, trip, and rank-eligibility states rather than a false percentage.
- Integrity findings explicitly distinguish quality limitation, platform signal, inconsistency, and data corruption. A platform mock signal is reviewable but never solely unranked; isolated impossible motion is questionable, repeated impossible jumps and invalid raw input are unranked, and corrupted input never supplies a trusted trip identity.
- Governed clean maneuver/vibration fixtures remain verified; GNSS loss and phone movement remain limited; focused mock, implausible speed, clock, dropout, unreliable-sensor, disagreement, missing-corroboration, impossible-jump, and corrupted-chunk cases preserve exact typed reasons and versions.
- M4.4 adds deterministic scoring version 1 over synchronized M3 evidence, accepted M4.2 events, and the matching M4.3 audit. Fixed-point 0–100 smoothness, braking, acceleration, and cornering dimensions require explicit physical opportunity and at least 80% usable evidence; absence is unavailable, not a perfect score.
- Stable contribution IDs retain source event IDs, base penalty, clamped activation-ratio severity, categorical confidence weight, and raw/applied milli-points. Limited events receive half impact but make results provisional; a single sustained strong maneuver is not automatically penalized, and road impact/phone movement never become driver-control penalties.
- Overall scoring requires at least two available dimensions, renormalizes fixed weights, cannot exceed the lowest dimension by more than 15 points, and is full/rankable only with all four direct dimensions plus verified integrity. Consistency remains explicitly unavailable inside trip scoring v1; M4.5 derives it separately at profile level, and no historical scores are persisted or recomputed.
- M4.5 adds deterministic Drive DNA version 1 over compact scoring-v1 observations. Each direct profile dimension requires five fully eligible, integrity-verified observations and uses a robust median; early, provisional, questionable, unranked, or missing evidence remains explicitly insufficient.
- Profile consistency is derived separately from scoring-v1 by averaging direct-dimension mean absolute deviations and subtracting twice that dispersion from 100. It requires at least three available direct dimensions, retains exact source trip/value/state/version evidence, and never changes trip overall/ranking results.
- Drive DNA profiles expose complete/partial/unavailable evidence states and immutable configuration/source snapshots. The M4.5 reducer still accepts a caller-supplied comparable cohort, while M4.6 now selects the governed local cohort before invoking it.
- M4.6 adds deterministic Drive DNA lifecycle version 1 with explicit uncalibrated, emerging, established, and recalibrating states. Establishment requires ten current eligible observations plus a complete M4.5 profile; one current observation begins emerging, and no evidence remains honestly uncalibrated.
- Candidate history is partitioned by opaque local personal scope, vehicle profile/class, and mount/sensor context. Vehicle, class, mount, sensor, and longer-than-90-day inactivity changes remain explicit recalibration reasons; only the latest 30 valid observations in the current epoch can contribute.
- Every lifecycle audit snapshots all candidates, per-trip inclusion/exclusion reasons, selected IDs/window bounds, scope/context, previous vehicle scope, recalibration reasons, config, and source versions. M4.6 adds no schema, persistence, account/network, permission, recorder, Flutter bridge/UI, score/ranking, or historical-recomputation change.
- M4.7 adds deterministic explanation version 1 over the unchanged M4 event, integrity, scoring, Drive DNA, and lifecycle audits. Every accepted event, integrity state/finding, score dimension/contribution, overall score, Drive DNA dimension, and lifecycle state now has a complete typed reason path with exact source references and full upstream version provenance.
- Explanation output uses stable localization keys, typed unit-bearing parameters, categorical roles, immutable snapshots, and explicit absent/limited-evidence reasons. It adds no generated prose, Flutter UI, persistence/schema, account/network, permission, recorder, historical recomputation, crash decision, or commentary-as-evidence path.
- M5.1 replaces the recorder-control bootstrap with a glanceable Ready/Drive experience over the unchanged versioned permission and recorder aggregates. The primary action precedes optional private export, prerequisites fail closed, and labels do not invent live speed, distance, duration, calibration, or confidence.
- Active recording now has a dedicated distraction-minimized mode with navigation suppressed from the shared recorder provider, compact GPS/motion/local-save health, persistent limitation warnings, a fixed End drive control, and explicit end-and-save confirmation. Large text, disabled animation, actionable semantics, loading/error, recovery, finalization, and export states are covered by Flutter tests.
- The final debug and release APKs launch on the Android 14 Tecno LH8n with the Start action above fold and exposed as an actionable 64 px semantics node. A full debug recording survived backgrounding and relaunch, exposed the device's persistent unreliable motion status without overstating GPS readiness, finalized locally, and left no service or QA trip after scoped cleanup; the original database hash and four pre-existing trip roots were preserved.
- M5.2 adds immutable presentation models and a read-only Drift repository over schema-v1 trip, chunk, event, score, and vehicle tables. History is newest-first with explicit empty/loading/error states; malformed aggregate evidence and chunk-count mismatches fail closed instead of becoming UI claims.
- Trip results are deep-link-safe and expose only persisted identity, duration, distance, completion/recovery, integrity/analysis state, governed events/scores when present, and aggregate chunk/sample evidence. Raw coordinates, routes, chunk paths, checksums, device identifiers, and opaque trip IDs are excluded from the UI model and semantics.
- Final debug and release APKs preserve all four pre-existing Tecno trips and the exact database hash. Physical QA verified history/detail/back navigation, compact result layout, aggregate evidence, release rendering, fatal-log cleanliness, and recorder-service inactivity; all temporary phone-side M5.2 UI dumps were removed.
- M5.3 adds immutable Drive DNA presentation models and a strict read-only latest-baseline adapter. Only an allowlisted versioned five-dimension snapshot can render values or recent deltas; unknown fields, lifecycle states, out-of-range values, inconsistent history windows, and evidence/count contradictions fail closed.
- DNA now uses an original custom-painted fingerprint/ring signature with textual dimension rows, complete/partial/unavailable profile state, distinct uncalibrated/emerging/established/recalibrating lifecycle state, eligible-history progress, version provenance, categorical confidence copy, and bounded persisted trend markers. Reduced motion removes interpolation, 2× text switches dense rows to vertical layouts, and semantics fully describe the graph without relying on color.
- Debug/release and explicit offline Tecno QA render the truthful uncalibrated state because production baseline persistence is not integrated. The exact database hash and existing trip data were preserved, connectivity was restored, logs were clean, no recorder service remained, and temporary phone-side M5.3 artifacts were removed.
- M5.4 adds a separate versioned map-data bridge that verifies complete app-private chunk evidence off the UI thread, applies governed GNSS sanity/gap decisions, and returns at most 4,096 transient display points without paths, checksums, device identifiers, or provider metadata. Strict Dart parsing fails closed for malformed, partial, contradictory, or unknown-version results.
- Trip results now render a dependency-free offline route canvas with fit-to-route geometry, distinct start/end markers, non-color gap cues, coordinate-free semantics, explicit loading/unavailable/error states, and truthful zero-byte unavailable tile-cache controls. No schema, dependency, network endpoint, account, recorder, analysis, or upload behavior changed.
- Physical profiling caught and fixed a first-build route decoder that retained roughly 940,000 irrelevant motion records. Complete chunk validation now retains only GNSS for display, reducing observed Java heap from about 239 MiB to about 17 MiB on the genuine 39-minute Tecno trip; optimized debug and release both rendered 2,122 points across 10 segments with 9 gaps while the phone remained fully offline.
- Final M5.4 Tecno QA preserved the exact database hash and all four trips, left no recorder service or fatal app logs, restored the debug APK, and removed all phone-side QA artifacts. Host gates passed with 138 Flutter tests, 214 native Kotlin tests, three trip-debug tests, and repository validation.
- M5.5 adds one immutable replay timeline and timer-free manual clock over existing recorded duration, verified route offsets, and allowlisted persisted event ranges. The same selected time drives labels, adjustable scrub semantics, gap-safe/dateline-safe route marker interpolation, a coordinate-free route/event evidence cursor, active-event state, and event-to-time seeking.
- Route and event evidence now fail independently. Times inside governed GNSS gaps have no marker; malformed or independently out-of-range persisted events are excluded rather than extending recorded evidence. M3.7 replay channels remain native-only, and M5.5 adds no autoplay, speed control, camera/path animation, dependency, platform bridge, schema, permission, account, or network behavior.
- Physical accessibility QA caught and fixed OEM semantics merging after widget gates had already passed. The Tecno now exposes separate coordinate-free route-image, adjustable-slider, and evidence-graph nodes; debug and release both scrubbed the genuine 39m17s route to 31:00 with synchronized marker/cursor while fully offline.
- Final M5.5 QA preserved the exact database hash and all four trips, left no recorder service or fatal app logs, restored the debug APK, and removed all phone-side QA artifacts. Host gates passed with 145 Flutter tests, 214 native Kotlin tests, three trip-debug tests, and repository validation.
- M5.6 extends the same controller with deterministic play/pause/replay, lifecycle pause, bounded 0.5×/1×/2× advancement, and manual-scrub pause. Completed verified path, gap-safe marker state, overview/follow framing, the evidence cursor, active persisted-event state, and event pulse phase all consume the one selected replay time.
- Disabled system animations remove autonomous playback and pulsing while retaining manual scrub and explicit camera controls. No dependency, native bridge, M3.7 channel exposure, schema, permission, account, provider, or network behavior changed.
- Final M5.6 Tecno debug/release QA exercised 2× playback, pause, replay-from-start, manual scrub, overview/follow framing, a governed gap, app-background pause, and coordinate-free semantics on the genuine 39m17s route. Wi-Fi/data remained off/off, the exact database hash and four trips were preserved, no recorder service or fatal crash appeared, debug was restored, and the five scoped phone artifacts were removed. Host gates passed with 149 Flutter tests, 214 native Kotlin tests, three trip-debug tests, and repository validation.
- M5.7 adds immutable cached commentary plans with six explicit tones, strict persisted-event allowlisting, deterministic safe copy variation, repetition context, auditable novelty/cooldown/cap selection, same-clock visibility, verified-midpoint map bubbles, and recorded-evidence expansion. It adds no model, provider, dependency, schema, native bridge, account, key, endpoint, or network behavior.
- Final M5.7 Tecno debug/release QA rendered all six tone controls and the truthful no-event state over the genuine 2,122-point route, verified Silent/Chill selection and replay advancement, kept Wi-Fi/data off/off, preserved the exact database hash and four trips, found no service or crash, restored debug, and removed four scoped artifacts. Host gates passed with 160 Flutter tests, 214 native Kotlin tests, three inspector tests, repository validation, and debug/release builds.
- M5.8 centralizes reduced-motion handling across platform animation-disable and accessible-navigation signals, adds static/manual replay alternatives, semantic result headings, score scale/provenance, text-and-icon evidence states, and strict persisted relative event-magnitude presentation. Phone movement remains magnitude-unavailable and event-confidence percentages remain hidden; no schema, dependency, native, recorder, account, or network behavior changed.
- M5.8 host validation passed with clean analysis, 164 Flutter tests, 214 native Kotlin tests, three trip-debug inspector tests, repository validation, and debug/release builds. Debug and release physical QA on the offline Tecno rendered the genuine 39m17s route (2,122 points, 10 spans, 9 gaps), exposed reduced-motion/manual replay semantics, scrubbed to 22:53, selected follow framing, returned through Android back, and preserved all four trips. No recorder service or app fatal crash appeared. Final debug was restored, the exact database hash was preserved, and all seven scoped device artifacts were removed.
- M5.9 adds a You > Data & Export surface backed by real aggregate app/database/raw bytes, a persisted manual/7-day/30-day/forever retention preference that never runs automatically, reviewed raw-cleanup candidates, truthful provider-neutral cache state, precise-private export, a separate redacted-summary format v1, and consequence-specific raw-only/whole-trip deletion confirmations.
- Native deletion validates canonical app-private trip roots and refuses active or pending-finalization recorder state. Strict versioned bridge parsing, fail-closed repositories, deterministic redaction, partial-failure reporting, and isolated destructive fixtures cover the privacy/data-integrity boundary without a schema, dependency, permission, account, provider, upload, or network change.
- M5.9 host validation passed with clean analysis, 180 Flutter tests, 219 native Kotlin tests, three trip-debug inspector tests, repository validation, generated/schema drift checks, and debug/release builds. Offline debug/release Tecno QA verified storage/retention rendering, both export pickers, and cancellation of both destructive confirmations. Final debug was restored; database SHA-256 `b6cb4afe541a277dae5b0b70a7cd9ed11b9824457833288e710548f64b21d99c`, four trips, 7,546 indexed/raw chunks, accepted M2.8 fixture, offline radios, and inactive recorder service were preserved; all 14 scoped UI dumps were removed.

- M6.1 links the Traelyx free-tier Singapore Supabase project to two versioned migrations. Three empty private tables (`profiles`, `vehicles`, `trip_summaries`) have explicit client grants and owner-only RLS; precise routes, raw telemetry, and API secrets are absent. The pre-existing `rls_auto_enable()` helper is no longer executable by `PUBLIC`, `anon`, or `authenticated`, while its database trigger remains enabled. The refreshed hosted Security Advisor has zero errors and warnings, and PostgreSQL 17 and existing CI checks pass. M6.1 recorded the dashboard exposure indicators as off; M6.3 subsequently verified real authenticated summary access.
- M6.2 optional email-link account UI, secure session and PKCE storage, Android callback registration, selective backup exclusion, and accountless navigation are implemented. Physical Android 14 Tecno QA verified real email links, encrypted session restore, local sign-out, successful refresh, offline refresh failure/recovery, and retained trip history. Warm/cold callback routing now opens Account; ordinary launch opens Drive. A misleading catch-all link-send connection message now distinguishes network, provider limit, service, rejection, and unknown errors. The final link succeeded after updating and restarting the app; the earlier failure's exact cause remains unknown. All 199 Flutter tests, analysis, repository validation, debug/release builds, and GitHub CI run 36221304374 pass. The implementation is committed and pushed; M6.2 is complete. Signing in does not upload local trips or grant upload consent.

- M6.3 implements explicitly consented compact snapshots, immutable account links, a durable foreground retry queue, and a non-destructive Drift v1→v2 upgrade. Hosted ownership/idempotency/conflict/anonymous checks passed with a disposable synthetic row and verified cleanup. Physical review/Keep local left four available, zero queued, zero synced, and 7,546 raw files / 59,570 KiB preserved. All 216 Flutter tests, analysis, generated/schema checks, local SQL tests, repository validation, three inspector tests, and debug/release builds pass. GitHub CI run 36224500242 passes PostgreSQL 17/RLS, Flutter/native tests, generated/schema checks, debug/release builds, and artifact gates for implementation commit `a228da9`. M6.3 is complete; no personal trip data was uploaded.

- M6.4 adds a schema-3 account metadata cache, explicitly reviewed profile/vehicle edits, idempotent mutation IDs, optimistic revision conflicts, durable foreground retries, and a two-field exact-username public lookup only for explicitly published profiles. Both hosted migrations and rollback-only access tests pass, including server rejection of a request whose intended owner differs from the session. Final guarded profile/vehicle saves confirm with zero queue. All 235 Flutter tests, analysis, generated/schema checks, repository validation, and debug/release builds pass. Physical private profile/vehicle saves, zero queue, cold cache restore, and 7,546 raw files / 59,570 KiB preservation pass. No personal trips or public profile were published. GitHub CI run 36228279521 passes all PostgreSQL 17, Flutter/native, generated/schema, build, and artifact gates for implementation commit `56083b3`. M6.4 is complete.

- M6.5 implements mutual friendship requests, participant-only name snapshots, account/revision guards, cancellation/removal/blocking, expiry/cooldown, request limits, and explicit consent. The approved hosted migration and synthetic transaction tests pass with fixture cleanup verified. All 244 Flutter tests, analysis, SQL suites, repository checks, and debug/release builds pass. Physical Social reload/no-match and data preservation pass; real-person requests were not sent. GitHub CI run 36244993247 passes all PostgreSQL 17, Flutter/native, generated/schema, build, size, and artifact gates for implementation commit `d79c5ae`. M6.5 is complete.

- M6.6 implements immutable accountless local analysis and separately consented friends-only comparisons by broad vehicle class. The approved production migration and rollback-only security tests pass. All 260 Flutter / 222 native tests, analysis, contract checks and debug/release builds pass. Physical synthetic analysis and live comparison reload pass with original raw data preserved. GitHub CI run 36250004115 passes every PostgreSQL 17, generated/schema, test, build and artifact gate for implementation commit `728254f`. M6.6 is complete.

- M6.7 implements private short-lived invitations, recipient acceptance plus driver confirmation, granular permission preferences, revocation/blocking and bounded audit history. The approved migration and hosted rollback-only tests pass; all 273 Flutter tests, local SQL suites, analysis and debug/release builds pass. GitHub CI run 36265444147 passes all gates for implementation commit `d8b3823`, including native tests and both APK builds. The final configured app is installed with all 7,546 raw files / 59,570 KiB preserved; physical inert opening, live reload, permission defaults and cancellation of invite review pass. No real invitation was created. M6.7 is complete. No personal telemetry upload or alert delivery is enabled.

## Partial

- Social supports friendships and experimental safe comparisons. Guardian pairing is implemented and hosted-tested; full CI and physical screen QA pass. Alert delivery remains unimplemented. You exposes account/profile/vehicle controls, data management, and diagnostics; local recording vehicle selection remains pending.
- Drive DNA presentation is implemented, but production does not yet persist governed M4.5/M4.6 baseline snapshots; existing physical trips therefore remain truthfully uncalibrated instead of being analyzed in Flutter.
- Automatic finalization does not run scoring. M6.6 adds explicit accountless local analysis with user-supplied mount orientation, preserving existing scores. Unanalyzed or unsupported physical trips retain honest unavailable states.
- Encrypted account session/PKCE storage is implemented; other future secret consumers remain outside M6.2–M6.3.
- Online basemap tiles, downloaded-region cache implementation, and provider selection remain unimplemented; verified local-canvas route rendering is available offline.

## Not implemented

- Personal-baseline persistence, user-facing comparison, localized explanation copy, and explanation UI.
- M3.7 replay-channel exposure and authoritative speed/acceleration/yaw/confidence replay graphs.
- Cloud trip restore and general cloud data deletion UI. M6.6 provides separately confirmed ranking-only withdrawal.
- Guardian alert delivery and safety-state delivery.
- ML models.
- Commentary provider integrations.
- Release pipeline.

## Known risks

- Generated Flutter Gradle compatibility flags emit AGP 9 built-in-Kotlin deprecation warnings; current builds and Kotlin tests pass.
- The centralized M1.1 palette is intentionally evolvable pending broader visual prototyping; consumers use semantic names rather than raw colors.
- Unknown or partial application schema-version-1 shapes deliberately fail closed instead of receiving an unaudited implicit repair. Android's standard `android_metadata` table is recognized as platform metadata and ignored by the application-table comparison.
- Android background/foreground-service behavior across OS versions/OEMs.
- M2 physical validation proves contextual permission/UI orchestration, lifecycle/process recovery, offline and GNSS-loss survival, real-GPS/dual-IMU capture, durable chunks, finalization/indexing, private export, and a 39-minute approximately 99%-locked motorcycle drive on one Android 14 OEM device. It does not prove controlled deep-sleep behavior, device-reboot recovery, battery-drain rate, mounted vehicle-frame vibration quality, or multi-version/OEM reliability.
- M3.4–M3.8 frame, filter/sign/hysteresis, mid-trip phone-move, GNSS-loss, impact, and synthetic-vibration behavior is covered deterministically, but mounted vehicle alignment, real motorcycle vibration, dynamic tilt/grade coupling, and filter tuning still require controlled physical fixture validation.
- M3.6 categorical tiers and the 15 m preferred-GNSS / one-second agreement-age / 0.5 rad/s agreement thresholds are deterministic synthetic baselines, not calibrated probabilities; multi-device physical fixture evidence may require a later versioned tuning change.
- M3.7's 100 ms display cadence and confidence severity ordering are deterministic synthetic baselines. M5.6 does not expose those native-only channels; its application playback covers the clock, verified route offsets, and persisted event ranges only. Replay-reduced values remain deliberately non-authoritative event/scoring inputs.
- M4.1 activation thresholds and M4.2 merge/debounce settings are deterministic synthetic baselines, not population-calibrated probabilities or scoring/legal boundaries. Mounted multi-device fixtures and later field regressions may require new versioned tuning changes.
- M4.3 integrity thresholds and rank-state reduction are synthetic policy baselines, not proof of manipulation. Mounted multi-device false-positive evidence requires sanitized regression fixtures and a new integrity version.
- M4.4 eligibility floors, weights, penalties, confidence factor, and overall guardrail are governed synthetic baselines, not population calibration or production-readiness claims. Controlled multi-device field evidence must promote a new scoring version rather than rewriting version-1 history.
- M4.5's five-observation eligibility floor, robust-median aggregation, and twice-dispersion consistency conversion are governed synthetic baselines, not population calibration or a universal competence claim. Controlled comparable-cohort evidence must promote a new Drive DNA version rather than rewriting version-1 history.
- M4.6's one/ten/thirty-observation gates and 90-day inactivity boundary are governed synthetic lifecycle defaults, not population calibration. Controlled field evidence must promote a new lifecycle version rather than rewriting historical baselines.
- M4.7 reason paths faithfully project those governed synthetic M4 inputs but do not validate localized wording or visual hierarchy. M5 rendering must preserve typed units, categorical uncertainty, source multiplicity, and the distinction between evidence, judgment, and commentary.
- M5.1 physical QA covers one Android 14 Tecno at its current viewport and an indoor finding-GPS state. It does not establish multi-device/OEM layout reliability, a new GPS-acquisition claim, controlled deep-sleep behavior, or later trip-result/replay performance.
- M5.2 physical QA covers the same Android 14 Tecno and its four retained local trips. It does not establish multi-device/OEM layout reliability or validate production score/event presentation with physically persisted M4 analysis because that integration does not yet exist.
- M5.3 physical QA covers the same Android 14 Tecno and validates only the genuine no-baseline state. Complete, partial, emerging, established, recalibrating, trend, provenance, reduced-motion, wide, and 2× text states are covered by Flutter tests but cannot be claimed as physical persisted-baseline evidence yet.
- M5.4 physical QA covers one Android 14 Tecno and one genuine retained route. The conservative UI-Automator readiness observation includes polling overhead and is not a precise app-runtime benchmark; multi-device/OEM performance and very large/fragmented-route field diversity remain unproven.
- M5.5 physical QA covers the same Tecno and one genuine route with no persisted governed events. Event activation/seeking, contradictory ranges, antimeridian interpolation, 2× text, and zero-duration events are deterministic tests rather than physical persisted-event or multi-OEM evidence.
- M5.6 physical QA covers the same Tecno and genuine route with no persisted governed events. Active-event pulsing and event selection remain deterministic painter/widget evidence rather than a physical persisted-event claim. UI-Automator also waits for an idle frame during continuous playback, so hierarchy capture was performed only after pause; this is an automation limitation, not evidence of an app stall.
- M5.7 physical QA covers the same Tecno and genuine route with no persisted governed events. Tone controls, truthful no-commentary state, route/replay integration, and release parity are physical evidence; anchored bubbles and evidence expansion remain deterministic domain/widget/map evidence rather than a physical persisted-event claim.
- M5.8 physical QA covers debug and release builds on the same Tecno and genuine route with active platform accessibility navigation. Static/manual replay, semantic state/scale text, route rendering, back navigation, offline operation, data preservation, and release parity are physical evidence; persisted score/magnitude paths remain deterministic repository/domain/widget evidence because the retained trips contain none.
- M5.9 physical QA is deliberately non-destructive on the retained Tecno evidence. Confirmation, cancellation, picker, storage, and release-parity paths are physical evidence; successful raw/trip deletion and partial-failure behavior are isolated native/repository/widget test evidence.
- On the Tecno LH8n, Android persistently reports calibrated-accelerometer status `0` / `SENSOR_STATUS_UNRELIABLE` while gyroscope status remains high. Maintainer testing identifies a repeatable positive Z-axis bias of roughly +0.03 g (+0.294 m/s²); Traelyx's stationary rehearsal independently preserved status `0` on all 16,413 accelerometer samples. This is a test-device calibration note, not a production-app offset: raw values/status remain unchanged, and any Tecno-specific fixture validation must account for the bias outside the production algorithm. M3.3 classifies selected unreliable evidence as degraded calibration, M3.5 subtracts the measured stationary reference without a phone-specific constant, and M3.6 propagates unreliable status as ordinary degraded evidence; physical fixture replay/tuning remains pending later M3 work.
- M6.4 physical QA covers private saves, explicit reload, upgrade, and cold cache restore on one Android 14 Tecno. Cross-account races, lost acknowledgements, conflicts, and public/private transitions are automated SDK/repository/rollback-only SQL evidence; simultaneous physical devices and real-profile publication were not tested.
- M6.5 physical QA covers one signed-in Android 14 Tecno, explicit empty-list reload, no-match public lookup, layout, and raw-data preservation. Relationship transitions, blocking, quotas, and cross-account isolation are synthetic hosted SQL/SDK/widget evidence; two physical accounts and real-person requests were not exercised.
- M6.6 physical QA covers a governed 80-second synthetic trip through the production native bridge and local persistence (8,741 ms), then live comparison reload on the restored normal app. All 7,546 raw files / 59,570 KiB remain. Consent/submission/withdrawal and friend projections are widget/SDK/hosted synthetic evidence; no personal trip was submitted. Mounted field scoring, population calibration and simultaneous physical accounts remain unverified.
- Online tile/provider selection and downloaded-region policy remain deferred; core route rendering and its zero-byte local-canvas cache behavior are established offline.
- Availability/diversity of labeled telemetry for ML.
- Free-tier cloud limits if adoption becomes large.
- APK/app-data growth if raw telemetry retention is unmanaged.

## Current step

**Current step:** M7.4/M7.5 acceptance follow-up before M8. Public source qualification and independent driving-event evidence remain dependencies. Redmi manual stationary recording/export passes with high reported IMU accuracy but no GNSS; no new trips are available this week. See `docs/exec-plans/active/M7_EVENTNET_ACCEPTANCE_FOLLOWUP.md`.
Actual local neural runtime/download activation remains conditional on accepted
quality/device evidence. Preserve Groq and built-in narration. Stop before M8;
M7 and prior sensor-model/physical/vehicle acceptance are not complete.
