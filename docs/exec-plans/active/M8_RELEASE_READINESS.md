# Execution Plan — M8.10 release readiness

**Status:** Current candidate checks complete at the tested scope — distribution held
**Owner:** maintainer and agent
**Milestone:** M8.10

## Scope

The maintainer authorized remaining release checks after M8.9 and requested a
readiness report. Verify the existing signed 0.1.0 build 2 artifacts and source
provenance. Draft local release notes and reconcile every checklist gate. Keep
the distribution hold active. Publication requires a later explicit instruction.

Use the release checklist, M7 handoff, signed upgrade evidence, performance
baseline and security policy. Preserve the ordinary phone app and user data.
Any longer recorder workload uses the isolated native QA package. Preserve
recording policy, delivered samples and all quality flags.

## Validation

- [x] Verify candidate APKs, source CI, permissions, checksums, size and secret scan.
- [x] Enable and verify private reporting with maintainer approval and update the security policy.
- [x] Run an offline install and upgrade smoke test with the signed ARM64 APKs under emulator translation.
- [x] Rehearse switching to the signed ARM64 candidate and restoring synthetic history into the development APK on an offline emulator.
- [x] Run an offline clean install and screen-off recording with the exact signed ARM64 candidate on the Tecno, then restore the development app and its trip history.
- [x] Run an offline fresh-install smoke test with the exact staged x86-64 APK.
- [x] Quantify monitor overhead, recorder CPU and delivered sensor rates.
- [x] Measure a longer unplugged screen-off recording and assess battery, thermal and continuity evidence.
- [x] Record the measured recorder optimization decision for a limited v0.1 preview.
- [x] Verify the private diagnostics email pilot before first publication.
- [x] Prepare local release materials and identify open acceptance gates.
- [x] Report actual readiness and stop at the publication hold.

M8.8 and M8.9 prove the tested x86-64 emulator paths. The translated ARM64
smoke test verified the signed build 2001 to 2002 upgrade and preserved a
synthetic trip byte for byte. The Tecno test adds native ARM64 clean-install
and recorder evidence. Native signed upgrades, ARMv7 runtime, broader OEM and
vehicle acceptance, signed-in provider operation and deferred model and Guardian
gates require separate evidence or an explicit release-scope disposition.

The maintainer selected [Apache-2.0](../../../LICENSE) for Traelyx source. A
clean rebuild and re-sign from `9c07cbb` produced the same APK bytes as the M8.9
candidate. The tagged source preview includes the project license. The local
`build/release/m8.10-9c07cbb/publication-materials/` directory contains the
verified APKs, checksums, project license, packaged notices and Material Icons
attribution, and a draft for a limited local-first preview. This fulfills the
local materials check under the [open-source policy](../../governance/OPEN_SOURCE_POLICY.md).
All four [licensed-source CI jobs](https://github.com/atrx07/Traelyx/actions/runs/50843315980)
passed, along with 28 local recorder operator tests and 54 local release
signing, inventory, privacy, and pilot tests.

The exact staged ARM64 candidate passed a fresh install, accountless launch,
screen-off recording, export, and cold History relaunch on a disposable offline
16 KiB emulator under translation. The exported synthetic trip had 42 valid
chunks. The Tecno test below covers native ARM64 clean-install execution.

### Emulator history restore rehearsal

The disposable offline emulator used the exact development APK saved for
rollback and the exact staged ARM64 release APK. The development app saved two
synthetic trips. The encrypted backup passed readback, SQLite integrity and
foreign-key checks, and verification of all 35 raw chunks. The release app
launched with empty History. After reinstalling the development APK, the
restored database and recorder file hashes matched before first launch. Both
trips reopened from History after launch. The latest `.tripdebug` export was
byte-identical to the pre-swap export. The SQLite snapshot had no active
write-ahead log.

The [Windows archive transfer procedure](../../reference/KNOWN_TOOLING_ISSUES.md#windows-adb-changes-binary-archive-bytes-sent-through-shell-stdin)
verified the transfer in the emulator before extraction. This rehearsal covers
local trip data. Android-held authentication and keys are outside its scope.

### Native signed ARM64 and Tecno history restore

The maintainer authorized a temporary development-app uninstall. Immediately
before removal, the verified encrypted backup matched the on-device SQLite
database and raw files, and the saved development APK matched the installed
APK. An inactive installation in a secondary Android profile had no local
files. The release test installed in the owner profile.

The exact signed ARM64 APK, version code 2002, passed a clean install on the
Tecno LH8n running Android 14 with 4 KiB pages. The installed APK matched its
signed hash and ran natively as `arm64-v8a`. The app opened offline with
empty History and completed the location and notification permission prompts.
The foreground recorder was active at all seven checks during the 36.893-second
screen-off interval. The stationary test trip reopened after a cold launch.

The development APK was reinstalled and the database and recorder file hashes
matched the pre-test backup before launch. The original recording permissions
and inactive secondary-profile installation were restored. History and a saved
trip reopened, and all original raw files still matched after relaunch. The
test covers one phone and a clean install. Signed upgrade evidence remains the
separate emulator run.

### Exact staged x86-64 fresh install

The staged signed x86-64 APK, version code 4002, passed a fresh install on an
API 37 emulator with 16 KiB pages. Its installed SHA-256 matched the staged
APK. All seven screen-off probes confirmed the recorder was active and the
emulator had no default network. The app finalized the synthetic drive,
exported a valid 43-chunk fixture, and showed it in History after cold launch.

The first install and recording reached History, then the final offline check
found cellular data had returned. The clean-install retry enabled airplane
mode and checked connectivity at each probe. The successful retry is the
offline evidence. The disposable emulator was shut down after the check.

The [publication handoff](../../reference/M8_RELEASE_READINESS_V1.md#publication-handoff)
records current candidate verification and remaining release decisions. M8.10
publication stays open under the distribution hold.

## Pre-publication diagnostics pilot

The maintainer authorized an invitation-only email pilot before first
publication. Use the signed candidate's existing redacted trip summary export
and optional device details for app diagnostics. The
[pilot guide](../../reference/DIAGNOSTICS_EMAIL_PILOT_V1.md) defines consent,
local attachment checks, private handling, and deletion.

The exact signed x86-64 candidate ran offline on an isolated emulator and
exported a synthetic trip through **You → Data & Export**. The actual JSON
passed the intake checker. Host tests reject wrong privacy flags, unknown or
duplicate fields, invalid values, oversized files and precise archives. The
maintainer confirmed that the test email and its synthetic JSON attachment
arrived in the dedicated inbox. The tester invitation is ready locally.

## Checkpoint

The [readiness ledger](../../reference/M8_RELEASE_READINESS_V1.md) identifies the
exact signed candidate, verified artifacts and outstanding gates. A local release
notes draft and verification report are in `.dart_tool/m8-release-readiness/`.
The maintainer authorized GitHub private vulnerability reporting. The setting
was enabled and the repository API returned `enabled: true`. The security
policy links to the private report form. Verification did not submit a report.

The isolated profile controller accepts a 30-minute recording window alongside
its original 10-minute default. It reports observer-thread CPU separately from
process CPU, matched recorder-thread tick deltas by role, and Android thermal
status when available. Production recorder behavior and the signed candidate are
unchanged. All 13 existing host operator tests, local compilation and profile
lint passed. The documented temporary Windows path-escaping correction resolved
the initial tooling failure, and the original ignored file was restored.

The physical Tecno has the isolated QA APK
`443f4cd52914e207452067b1bceb7493ecd2859d609a95161fe098bd08c45d3e`.
The controller reached `ready_to_unplug_and_lock` after taking the ordinary app
preservation fingerprint. Unplugging and locking start the autonomous window
after a 10-second settle. Allow about 35 minutes for recording, idle and
finalization. Collect with `tool/performance_device.mjs --phase collect` and the
ignored `.dart_tool/m8-release-readiness/recorder-before.json` checkpoint after
reconnection. Before starting or repeating anything, inspect the existing run's
aggregate progress and preserve a failed run for scoped diagnosis.

## Sustained run outcome

The timed recording completed for 1,807.274 seconds while discharging. USB
reconnection interrupted the separate idle phase at 80.447 seconds. One of 180
recording probes was screen-on. The strict protocol failed. The saved evidence
supports the bounded recording observation in the [readiness ledger](../../reference/M8_RELEASE_READINESS_V1.md).
Native and host checks agree on 3,325 intact chunks, complete finalization and
motion coverage gaps below 207 ms for the full QA fixture. The exact QA fixture
was backed up before scoped cleanup. Ordinary app preservation hashes matched
before and after. No rerun is waiting. Applicable release gates remain open.

The maintainer waited the full 35 minutes on the rerun. The recorder finalized,
but Android killed the isolated QA process after idle had begun. The exit record
shows SIGKILL and does not identify its cause. The original source wrote the full
result only after idle and reopened with a stale start action. A fresh guarded
controller will preserve a finalized recording checkpoint before idle and refuse
to restart over a retained journal. Archive prior QA results and checkpoint files
before arming another run, including `performance-recorder-checkpoint-v1.json`
when present. The collector reports a recovered checkpoint as incomplete.

Both the host decoder and native inspection verified the rerun's 1,834 chunks
with no recorder error. Motion had no gap of 188 ms or more. The rerun had zero
GNSS fixes and an average of about 101 Hz on each motion stream over the full
fixture. The prior run delivered about 201 Hz and had GNSS fixes. Do not treat
their CPU difference as an optimization. The QA-only backup was retained and
cleanup passed. No new test has been armed.

The repaired isolated profile APK is
`d01a18106b727155b3b8d1b1a0b3855e408ce75b14e4be6fb1c4d4dfa3e03a9b`.
Local compilation, profile lint, 13 existing host operator tests and repository
validation passed. A device smoke test used an empty temporary QA journal
sentinel and confirmed a start request left the existing report byte-identical
and started no recorder. The collector also recovered an isolated synthetic
checkpoint as incomplete and reverified ordinary app fingerprints. The
temporary sentinel and checkpoint were removed. The third run recovered a full
1,807.550-second recording from the durable checkpoint. The four screen-on
probes and idle-phase SIGKILL preclude strict acceptance. The last idle probe
was at 40.197 seconds. Both decoders agreed on 1,843 intact chunks, zero GNSS
fixes and successful finalization. The scoped backup and cleanup completed,
and ordinary app fingerprints matched. Investigate the separate idle control
before repeating another full recording run.

### Standalone idle diagnostic

Use the isolated profile QA APK and `tool/performance_device.mjs --phase idle`
to rehearse the same three-minute, instrumented idle observer independently of
recording. The shell-protected entry point waits for USB unplug and manual
screen lock before collecting. It checks that the QA recorder is idle and
leaseless at preflight and completion. The observer uses the existing bounded
QA CPU lease. Production service configuration, permissions, and APKs are outside
this change.

Use a fresh ignored host checkpoint for each attempt and archive any previous
idle-only progress, partial and result files before repeat. The standalone mode
keeps its files separate from paired recording evidence. Probes record relative
elapsed time and screen-interactive state. The collector can recover an
interrupted idle partial as incomplete and rechecks ordinary app data. Verify
the process outcome and elapsed versus uptime after a four-minute unplugged
handoff. A standalone diagnostic evaluates the observer's survival and cannot
substitute for a paired sustained recording and idle measurement.

The isolated QA build
`091b0a9e5153ec58579452d1473608d137b4ffd55699eb02da9b82a7c121be02`
compiled and passed profile lint, 38 native recorder tests, 13 host operator
tests, and repository validation. The exact APK was verified on the Tecno.
The standalone controller reached `ready_to_unplug_and_lock` with no active
QA recorder. The two saved probes showed the screen off and battery
discharging. PowerManager forced the observer's partial wake lock off twice.
After the second removal, battery history recorded 217.046 seconds of CPU
suspend. The QA controller wrote a failure report after the phone woke and
received USB power. PowerManager gave no reason for the removals and Android
recorded no new process termination. The standalone run confirmed a gap in
the idle observer, and ordinary app fingerprints matched. Validate an idle
method that accounts for suspend before repeating the long recording. See the
[sanitized power correlation](../../reference/M8_RELEASE_READINESS_V1.md).

### Passive idle measurement

The passive operator `tool/passive_idle.mjs` reads Android's BatteryStats
history over USB before and after the observation. It starts no application
service or wake lock and issues no commands while the phone is unplugged. The
maintainer unplugs, locks the screen, leaves it unused for four minutes, and
reconnects. The tool measures a fixed 180 seconds after a 10-second settle,
using recorded screen, charging, and CPU transitions. CPU suspend is counted
inside the elapsed window. The ordinary app's preservation fingerprints must
match on collection.

Run `--phase prepare` with `--adb`, `--serial`, and a fresh `--checkpoint`
under `.dart_tool/` while the Tecno is plugged in. After reconnect, use
`--phase collect` with the same checkpoint and a fresh `--output` under
`.dart_tool/`. The checkpoint pins the same device and boot and a hashed
history cursor. The operator rejects a missing or ambiguous cursor, a history
reset, unknown CPU state, and a screen wake or charging before the window ends.
It keeps the raw Android history in memory and saves only a small checkpoint
and aggregate report. The battery values are rounded, last-reported levels.

This control measures natural device idle, including CPU suspend. A successful
short trial validates the method on this Tecno. The paired release check and
recorder battery attribution remain open.

Host validation passed 23 operator and performance tests, including Windows
ADB line endings, historical power-state conflicts, and retroactively recorded
suspend transitions. The Tecno trial passed after the unplugged handoff.
Battery history covered all 180 seconds screen-off and unplugged, including
140.368 seconds suspended and 39.632 seconds awake. The last reported rounded
battery level at both endpoints was 39%. Ordinary app fingerprints matched.
For a future paired rehearsal, preserve recorder finalization and anchor the
passive idle window after it so the QA observer's wake lock stays out of the
idle control.

### Paired sustained recording and passive idle

While USB is connected, run `tool/passive_idle.mjs --phase prepare-paired`
with the scoped ADB arguments and a fresh local checkpoint. It brackets one
screen-off transition in Android's battery history between two readings of the
device's suspend-inclusive boot clock. The phone wakes again after calibration.
Calibration rejects ambiguous transitions and brackets wider than five seconds.

Arm `tool/performance_device.mjs --phase recorder --recording-seconds 1800`
with `--paired-checkpoint` pointing to that calibration and a separate recorder
`--checkpoint`. The recorder's own lease covers the recording. The isolated
controller verifies the finalization record and persists a checkpoint. It
removes its foreground notification,
releases the short QA finalization lease, and records the passive handoff time.
The controller retains the QA-owned raw fixture and the exact recording window
bounds for verification after USB reconnect.

After the full 35-minute handoff, collect the recorder report first. Then run
`tool/passive_idle.mjs --phase collect` with the calibration checkpoint and
`--recorder-report` pointing to that local recorder output. The two reports
must match the same run ID. Battery history measures a 180-second idle window
starting ten seconds after the latest possible handoff. A recording error,
interrupted screen-off period, uncertain handoff, or early recharge keeps the
paired release check open. Keep raw evidence and device identifiers out of Git.
Recorder collection runs the isolated inspector only with USB power restored
and the QA services stopped. The inspector checks the matching journal,
finalization, raw integrity, and the original motion coverage thresholds within
the saved window.

The isolated QA APK
`39ceeb418e8061fb754bf7abd185c887537c0e3ae810809d1c196cd65e2a47dc`
built with development signing. Profile lint, Android test compilation, 38
native recorder tests, 26 host tests, and repository validation passed. The
exact APK was installed and verified on the Tecno. The physical clock
calibration bracket was 940 ms. The paired controller reported
`ready_to_unplug_and_lock` for the matching run ID, with the isolated recorder
running. The maintainer was asked to wait 35 minutes from unplugging.

The ignored checkpoints are
`.dart_tool/m8-release-readiness/paired-recorder-before.json` and
`.dart_tool/m8-release-readiness/paired-passive-before.json`. Collect the paired
recorder output before evaluating passive idle after USB reconnect. The run
passed the 1,808.067-second recorded window with zero screen-on probes. Native
and host inspectors agreed on 2,839 intact chunks and completed finalization.

That paired idle check failed. PowerManager forcibly removed the QA
finalization wake lock after 10.051 seconds, and the CPU suspended while
post-finalization validation was pending. The handoff marker was written
301.735 seconds after recorder finalization, after reconnect. A separate
retrospective window starting ten seconds after the latest possible recorder
finalization was screen-off and unplugged for 180 seconds, including 178.419
seconds of observed CPU suspend. It overlapped pending QA validation. Preserve
the formal failure and move expensive fixture validation past handoff and onto
the host-side collection path before repeating the paired run.

### Rehearse deferred fixture validation

Use `--phase prepare-paired --rehearsal` for clock calibration and
`--phase recorder --recording-seconds 30 --paired-checkpoint` for the short
rehearsal. Allow five minutes unplugged with the screen off. On reconnect,
preserve the raw handoff report and check that it has the handoff timestamp and
pending fixture status before the collector runs the inspector. Verify that
the collected report includes exact measured-window quality and that the
paired passive window passed. The short rehearsal tests ordering and timing.
The sustained release gate stays open.

The new QA recorder APK is
`ebf394479a16d4a0fb4aa41f593904a53536c58c65fad5eebba551bac2bf63c7` and its
isolated inspector is
`a5bb8958d8c73de0346fac71c3a0dba56fe8a7662d2e5b76db9e7fa3e7cbcdc7`.
Profile build, Android test compilation, profile lint, 38 native recorder
tests, 28 host tests, and repository validation passed.

The five-minute Tecno rehearsal passed. The clock calibration bracket was
1,250 ms. The 30.174-second recording window stayed screen-off. The raw
report captured before the inspector showed the handoff 13 ms after recorder
finalization with fixture validation pending. After reconnect, the inspector
verified 70 intact chunks. Independent decoding matched the exact window
sample counts and maximum gaps. The 180-second passive window after the
10-second settle was unplugged and screen-off, with all 180 seconds accounted
for as CPU suspend. Rounded battery endpoints were both 72%.

The verified fixture was archived locally and only the journal-owned QA trip
was removed. Ordinary recorder, Guardian, and preference fingerprints matched
after cleanup. The full paired run used the same verified QA APKs.

### Sustained run with deferred fixture validation

The full 35-minute Tecno protocol passed. The clock calibration bracket was
1,110 ms. The timed recorder ran for 1,807.727 seconds, with all 180 probes
screen-off. The 26 ms finalization-to-handoff interval was captured before
the reconnect inspector started. The inspector and independent host decoder
agreed on 1,835 intact chunks and exact window counts and gaps. The motion
streams delivered about 100.6 Hz each, with gaps of 84.529 ms for the
accelerometer and 174.110 ms for the gyroscope. There were zero GNSS fixes.

The passive idle control covered all 180 seconds unplugged and screen-off,
with 178.215 seconds of CPU suspend and 1.785 seconds awake. The maintainer
reported receiving Wi-Fi notifications during the run. The recording probes
and battery history showed no screen wake in the required interval. Rounded
battery level changed from 72% to 71% during recording and was 71% at both
idle endpoints. Battery temperature was 32–34 °C during recording and all
sampled thermal statuses were 0. The recorder process averaged 11.548% of one
CPU core, including 0.270 percentage points on the QA monitor thread. The
charge-counter drop was 50,000 µAh, with resolution and calibration unverified.
The previous higher CPU measurements used different delivered motion rates
and GNSS conditions. The [recorder release decision](../../reference/M8_RELEASE_READINESS_V1.md#recorder-release-decision)
defers optimization for a limited local-first preview and retains the
higher-load profiles for a matched follow-up.

The verified QA fixture was archived locally and scoped cleanup removed only
that journal-owned trip. Ordinary app fingerprints matched after cleanup.
The signed release candidate and production recorder are unchanged. M8.10
remains active and publication remains on hold.
