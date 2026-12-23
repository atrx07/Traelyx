# M8.10 release readiness

**Status:** Current candidate checks complete at the tested scope. Distribution held.

## Candidate

The staged signed candidate is version `0.1.0+2` from
`9c07cbb10b7dd15eb130b9e6d43fc6094a3e35fe`. This source includes the
project license. A clean local rebuild and signing with the pinned key produced
APKs byte-identical to the original M8.9 candidate built at
`426cc3c3939325b048c531388bf1683b685d6ec4`. The new signing receipt binds the
same APK hashes to the licensed source. The proposed tag `v0.1.0` matches the
packaged version name and was absent from the remote when checked. GitHub
lists no prior release. The signed predecessor in the upgrade test was the
internal M8.7 build, version `0.1.0+1`. All four
[original candidate source CI jobs](https://github.com/atrx07/Traelyx/actions/runs/50512854737)
passed. The [earlier documentation-only run](https://github.com/atrx07/Traelyx/actions/runs/50641617711)
encountered HTTP 403 fetching the checksum-pinned SQLite asset before validation.
The failed job passed on attempt 2 with the pin intact. The [QA instrumentation CI](https://github.com/atrx07/Traelyx/actions/runs/50642631142)
and [security policy CI](https://github.com/atrx07/Traelyx/actions/runs/50643189264) also passed.

All three local APKs passed the pinned v2/v3 signature, SHA-256, version, ABI,
alignment and ZIP checks. Their packaged manifest and backup/transfer audits
passed against the approved release policy. The artifact scan found no unknown
matches for the common credential patterns checked. The existing Android
Firebase public client value was recognized from local configuration, with no
values printed. The rechecked, local publication materials are under ignored
`build/release/m8.10-9c07cbb/publication-materials/`. They contain the signed
APKs, checksums, the project license, third-party notices, and draft release
notes. The local source archive preview contains the license and matches the
version in the proposed tag source.

| ABI | Version code | APK bytes | Delta from M8.7 | Bundled model bytes |
|---|---:|---:|---:|---:|
| arm64-v8a | 2002 | 23,364,566 | 0 | 0 |
| armeabi-v7a | 1002 | 20,902,880 | 0 | 0 |
| x86_64 | 4002 | 24,798,151 | 0 | 0 |

## Gate review

| Gate | Disposition |
|---|---|
| Source, formatting, analysis, tests, fixtures and repository contracts | All four [licensed candidate source CI jobs](https://github.com/atrx07/Traelyx/actions/runs/50843315980) passed. All 28 host recorder tests and 54 local signing, privacy, inventory, and pilot tests passed. |
| Release build and signature | Passed for three local APKs. |
| Install, upgrade and locked-screen smoke | The exact staged x86-64 APK passed offline clean install, screen-off recording and cold History on API 37 with 16 KiB pages. Signed x86-64 upgrade preserved the prior trip. The exact signed ARM64 candidate passed the same clean-install path natively on the Tecno. Signed ARM64 upgrade passed under emulator translation. ARMv7 has package evidence only. |
| Database migration and history | M8.4 host migration/retry rehearsal passed. M8.9 preserved the 80-chunk archive byte for byte and saved a new trip on the current schema. |
| Backup, transfer and permissions | Packaged audit passed for all three candidate APK hashes. OEM execution remains outside the audit. |
| Cloud authorization and payload | No Supabase source changed since the M8.3 audit. M8.5 changed provider failure text and settings feedback. No request contract or live provider acceptance change. |
| Artifact credentials | Common secret-pattern and forbidden filename scan passed on the actual signed candidates. |
| Private reporting | GitHub private vulnerability reporting is enabled and verified through the repository API. The [security policy](../../SECURITY.md) links to the private form. |
| Voluntary diagnostics pilot | The [email intake checker](DIAGNOSTICS_EMAIL_PILOT_V1.md) accepted a synthetic redacted summary from the signed candidate. The maintainer confirmed receipt of the test email and JSON attachment. The tester invitation is ready locally. |
| Open-source licensing | The source archive preview includes the maintainer-selected [Apache-2.0 license](../../LICENSE). The staged binary distribution includes the project license, both complete notice payloads from all three APKs, and the bundled Material Icons attribution. |
| APK and model size | All APK byte sizes match M8.7. No bundled model artifacts. Arm64 is under the provisional size budget. |
| Critical regression and recorder cost | The full paired Tecno recorder and passive idle protocol passed. The bounded v0.1 efficiency decision is recorded below. |
| Checksums, notes and known limits | The staged APKs match the pinned signatures, original installed hashes and SHA-256 list. The local notes cover known compatibility, physical, privacy and model limits. |

The physical and scientific acceptance gates in the [M7 handoff](M7_HANDOFF_V1.md)
remain open. Unaccepted inference stays disabled. Before publishing, explicitly
resolve the carried M6.8/M7 scope and applicable physical/OEM release limits.
Signed emulator checks do not settle those gates. No release or tag was created.

## Signed ARM64 emulator smoke

A fresh Pixel 10 API 37 emulator used 16 KiB pages and Android's
`libndk_translation.so` ARM64 bridge on an x86-64 system image. The exact M8.7
and M8.9 signed `arm64-v8a` APKs installed with `--abi arm64-v8a`. Android
reported `primaryCpuAbi=arm64-v8a`, and each installed APK matched its local
signed hash. The predecessor (2001) launched offline, completed Android
permission setup and saved a synthetic drive. An in-place update to 2002
preserved app UID, first-install time and permission grants. It retained the
original History entry and re-exported its 23-chunk `.tripdebug` byte for
byte. A second offline synthetic drive saved on 2002. Both completed drives
appeared in History.

| Version code | Signed APK SHA-256 |
|---|---|
| 2001 | `3387ddae9072ad995af9d7682b99e9db53e2e4ddc1098028583b2310525ef5e5` |
| 2002 | `8add76077b008b4eaf1abbc1348206658a151c67aed030dd26d10b6fa40c7372` |

This checks installation, app execution and local data continuity under
translation. The synthetic archives are local and excluded from Git. The
native test below adds evidence for a fresh install on one phone.

The staged ARM64 candidate (2002) also passed a fresh install on a separate
16 KiB API 37 emulator using `libndk_translation.so`. The installed APK matched
its signed SHA-256. The accountless app recorded across seven screen-off probes
while offline, finalized and exported a 42-chunk synthetic trip, and showed the
saved drive in History after a cold relaunch. The disposable emulator was shut
down after verification.

## Native signed ARM64 Tecno smoke

The exact staged version 2002 passed an offline native ARM64 clean install on
the Tecno LH8n running Android 14 with 4 KiB pages. All seven probes found
the recorder active during the 36.893-second screen-off interval. The stationary trip
finalized and reopened in History after a cold launch. The development APK
and trip snapshot were restored after the test. The database and raw file
hashes matched the backup before the restored app launched. The original
History reopened and every raw file still matched after launch.

Separate emulator runs provide signed upgrade evidence. ARMv7 runtime and
compatibility across OEMs remain open.

## Sustained recorder observation

The Tecno's [aggregate result](m8-sustained-recorder-v1-result.json) records
1,807.274 seconds of unplugged recording. The controller waited for discharging
and a locked screen before settling and starting the timed window. Reconnecting
interrupted the separate idle phase after 80.447 seconds. One of 180 recording
probes found the screen on. That sample's cause and duration are unknown. The
run cannot satisfy the strict screen-off or complete idle criteria.

Process CPU averaged 39.688% of one core, with 0.257 percentage points on the
monitor thread. Matched IMU and writer threads accounted for 20.662 and 18.266
points. Delivered committed motion was about 201 Hz on each channel for a
100 Hz request. The 30-minute window moved battery level from 26% to 24%, with
reported battery temperatures of 31–33 °C and Android thermal status 0 at every
probe. These are device observations. The level and charge counter are coarse,
and the curtailed idle phase cannot establish attributable recorder drain.

Host and native verification independently found 3,325 intact and ordered raw
chunks and successful finalization over the full QA trip, including pre-window
warm-up. Motion coverage gaps stayed below 207 ms. GNSS coverage had a gap of
about 254 seconds, and the accelerometer reported unreliable throughout.
The verified QA backup stays local. Cleanup removed only the journal-owned
fixture and the ordinary app preservation fingerprints still matched afterward.

The observed CPU cost is primarily acquisition and writing, with limited direct
monitor overhead. Keep the wake policy and source samples intact. A follow-up
optimization should profile those paths with continuity, rate and quality retained.
The rerun reached recorder finalization and entered unplugged idle. Android
reported an unexplained SIGKILL of the isolated QA process during idle, about
four and a half minutes before the app reopened after reconnection. The last
idle probe was at 10.098 seconds. Reopening the old controller attempted the
start action again and wrote a preflight failure while the QA journal was still
present. The partial recorder measurements and finalized raw fixture survived.

Host and native checks matched on 1,834 intact chunks, zero GNSS fixes and
motion gaps below 188 ms. Full-fixture motion averaged about 101 Hz per stream,
compared with about 201 Hz during the first recording window. At the rerun's
last unplugged recording probe (29 min 57 sec), CPU averaged 10.738% of one core
and battery level had moved from 41% to 40%. Battery temperature was 30–32 °C.
The different motion rates and GNSS availability prevent a direct efficiency
comparison. The isolated fixture was backed up privately and cleaned.

The QA controller now checkpoints recorded measurements once finalization
succeeds, before entering idle. A retained journal prevents activity recreation
from starting another test over owned evidence. The collector can recover the
checkpoint as an incomplete result. A strict screen-off and complete idle pass
remain open, along with recorder efficiency acceptance.

On the third attempt, the repaired controller preserved its checkpoint after
1,807.550 seconds of unplugged recording. Four of 180 probes found the screen
on. The controller records the count, so individual screen-on times and their
cause are unavailable. Android reported SIGKILL during the separate idle
phase, with no identified cause and a last idle probe at 40.197 seconds.

The host and native decoders agreed on 1,843 intact chunks and successful
recorder finalization. The largest motion gap was 229.497 ms across the full
fixture. The run had zero GNSS fixes and unreliable accelerometer accuracy.
Delivered motion was about 101 Hz per channel. Process CPU averaged 8.461% of
one core, including 0.247 percentage points on the monitor thread. Battery
level moved from 33% to 31%, with reported battery temperature of 34–35 °C
and Android thermal status 0 at every recorder probe. The incomplete idle
control leaves attributable battery drain unresolved. The private QA backup
and scoped cleanup passed, and the ordinary app fingerprints still matched.

The standalone idle diagnostic used the same QA observer without a recorder
workload. The two saved probes were screen-off and discharging. The last probe
was at 10.131 seconds. PowerManager logged two forced removals of the QA
observer's partial wake lock. The second was 33 ms before the last partial
write. Battery history shows the CPU stopping 199 ms after that lock release
and resuming 217.046 seconds later. The wake-lock release and reacquisition
intervals matched across the power and battery histories. USB power appeared
3.668 seconds after CPU resume. The controller wrote its incomplete report
227.224 seconds after the last partial write.

The forced wake-lock removal and subsequent CPU suspend explain the sampling
gap. The observer waits using an uptime-based clock, so those waits pause in
deep sleep. PowerManager did not report the reason for forcing the removals,
and the retained DeviceIdleController history showed no mode transition in the
run window. No new QA process termination was recorded. The preceding paired
runs' SIGKILLs remain unexplained. Ordinary app fingerprints matched. The
standalone observation left paired battery and idle acceptance open at that point.
[Android clock semantics](https://developer.android.com/reference/android/os/SystemClock),
[AOSP battery-history CPU tracking](https://android.googlesource.com/platform/frameworks/base/%2B/d0db6f0/core/java/com/android/internal/os/BatteryStatsImpl.java).

The [passive idle operator](../../tool/passive_idle.mjs) passed a separate
four-minute Tecno trial without an app observer. Reconstructed battery history
covered the fixed 180-second unplugged, screen-off measurement window after
the settle period. It accounted for 140.368 seconds suspended and 39.632
seconds awake. The last reported battery level at both endpoints was 39%.
Battery level resolution limits what can be inferred about drain. Ordinary
app fingerprints matched. The standalone trial covered idle only.

## Paired recording result

The Tecno passed 1,808.067 seconds of unplugged recording with all 180 probes
screen-off. Native and host inspection agreed on 2,839 intact chunks and
successful finalization. The exact measurement window delivered about 198 Hz
per motion stream, with gaps below 15 ms and 1,659 GNSS fixes. The longest
GNSS gap in that window was 54.733 seconds. Unreliable accelerometer accuracy
remained flagged throughout the raw fixture. Process CPU averaged 39.765% of
one core, including 0.276 percentage points on the monitor thread. Battery
level moved from 39% to 37%, reported battery temperature stayed at 35 °C and
Android thermal status stayed at 0. These observations cover this workload and
device.

The paired passive check failed because the QA handoff marker was late.
PowerManager forced off the finalization wake lock after 10.051 seconds. The
CPU suspended with post-finalization validation pending. The handoff marker
was written 301.735 seconds after recorder finalization. USB power had already
returned about 8.707 seconds before the latest calibrated handoff instant.

Using only the verified recorder-finalization marker, a retrospective
three-minute window was screen-off and unplugged with 178.419 seconds of CPU
suspend. Battery level remained 37% at both rounded endpoints. This interval
overlapped pending QA validation and was retained as a diagnostic observation.
Fixture verification and cleanup were scoped to the backed-up QA recording.
The ordinary app preservation fingerprints matched after cleanup.

## Deferred fixture validation rehearsal

The five-minute Tecno rehearsal verified the revised handoff. The 30.174-second
recording window stayed screen-off. The report captured before inspection
showed passive idle handed off 13 ms after finalization with fixture validation
still pending. After reconnect, native and independent host inspection agreed
on 70 intact chunks and the exact recording-window sample counts and gaps.

With a 1,250 ms clock bracket and a 10-second settle, battery history recorded
180 seconds of CPU suspend in the full 180-second unplugged, screen-off idle
window. The last reported battery level was 72% at both endpoints. Only the
archived QA fixture was removed. Ordinary app fingerprints matched after
cleanup. This rehearsal verified handoff timing ahead of the sustained run.

## Sustained recording and passive idle result

The full 35-minute Tecno protocol passed. Recording lasted 1,807.727 seconds
with zero screen-on probes out of 180. Fixture validation was still pending
at the 26 ms handoff and ran after reconnect. Native and host inspection agreed
on 1,835 intact chunks and the exact recording window counts and gaps. Each
motion stream averaged about 100.6 Hz and the maximum window gaps were below
175 ms. The fixture had zero GNSS fixes and retained unreliable accelerometer
accuracy flags.

The passive window was screen-off and unplugged for 180 seconds, including
178.215 seconds of CPU suspend and 1.785 seconds awake. Battery history showed
no screen wake through the required interval despite reported notifications.
Rounded battery level moved from 72% to 71% during recording and was 71% at both
idle endpoints. Battery temperature was 32–34 °C and the reported Android
thermal status stayed at 0 in the recording probes. Recorder-process CPU
averaged 11.548% of one core, including 0.270 percentage points on the QA
monitor thread. The earlier roughly 40% observations had different delivered
motion rates and GNSS activity.

The verified fixture was archived locally. Only the journal-owned QA trip was
removed and ordinary app fingerprints matched after cleanup. This evidence
covers the isolated QA recorder on one phone. The native signed clean-install
test provides separate evidence. Broader OEM and vehicle acceptance stays open.

## Recorder release decision

Defer recorder optimization for the proposed limited v0.1 preview. The sustained
test verified evidence continuity, successful finalization and return to CPU
suspend. The 32–34 °C battery temperatures and thermal status 0 belong to the
tested stationary workload. At roughly 100 Hz per motion channel and zero GNSS
fixes, CPU averaged 11.548% of one core. Earlier roughly 198–201 Hz runs averaged
about 40% and involved different GNSS conditions. The workload difference and
coarse battery readings prevent a general battery or efficiency conclusion.

The release checklist requires a measured rationale, and the performance budget
has no final numeric recorder limit. The evidence supports leaving the recorder
as built for a limited local-first preview. Preserve the higher-load profiles
for a matched motion-rate and GNSS comparison before changing sampling,
batching, compression, or wakefulness. Publish the tested limits in the notes.
Broad OEM and vehicle reliability, native signed upgrades, and sustained
field efficiency still need evidence for a broader claim.

## Proposed preview scope

The candidate supports testing local recording, saved history, replay and
deterministic scoring. The Tecno passed a native signed ARM64 clean install
and screen-off recording. Signed ARM64 upgrade evidence comes from translated
emulator execution. ARMv7 runtime and broader OEM coverage remain unverified.
The separate emulator [rollback rehearsal](../exec-plans/active/M8_RELEASE_READINESS.md#emulator-history-restore-rehearsal)
preserved the local database and 35 raw chunks and reopened both synthetic
trips after reinstalling the development app. The latest export matched byte
for byte. Hosted account and provider flows have limited release runtime evidence.
Guardian registration and sending are debug-gated. Unaccepted inference and
the local neural narrator remain unavailable.
The carried M6.8/M7 technical gates stay open. A limited-preview decision and
separate approval to publish are maintainer decisions.

## Publication handoff

The staged candidate is version `0.1.0+2` at `9c07cbb`. Rechecks matched all
three staged APKs to their signed receipt and SHA-256 list. The source archive
preview, Apache-2.0 license, third-party notices and release notes are present.
The exact-source CI run succeeded and GitHub private vulnerability reporting is
enabled. The `v0.1.0` tag is unused and GitHub shows zero published releases.

M7.4 still needs qualifying evaluation data and M7.5 depends on the accepted
model. The maintainer prioritized both before publication. The release decision
also needs a scope disposition for the carried M6.8 gates and the uncovered
native signed upgrade, ARMv7 runtime, other OEM and signed-in provider paths.
Publish only with separate maintainer authorization.

This evidence follows the exact staged binaries. If accepted M7 work changes
the release payload, select the resulting source, rebuild and re-sign the
candidate, rerun the applicable candidate checks, and refresh the checksums
and release notes before publication.
