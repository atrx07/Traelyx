# Traelyx — Priority Queue

> Keep this file concise. Detailed tasks belong in active execution plans.

## Current gate

The maintainer prioritized M7.4 and M7.5 before further release work on
2026-12-21. Resume M7.4 with evidence collection and qualification. A new
candidate requires compatible sensor data, independent labels and locked
driver-held-out evaluation groups. M7.5 depends on M7.4 acceptance. The staged
M8.10 candidate remains under the distribution hold.

Keep [the synthetic benchmark](docs/reference/EVENTNET_SIM_V1.md) for regression.
The standalone ARM64 check passed on generated inputs. Evaluate a future
eligible classifier with the native quality sidecar and measure the full
recording workload. Preserve the static int8 failure and separate weight-only
result. Neither supplies independent labels or reviewed ordinary hours.

After [EventNet v2 pilot 01](docs/reference/EVENTNET_V2_PILOT_01.md),
the immediate research blockers are authorized BATON training signals
and readable Q-Brake acquisition and calibration evidence. Keep the
InterestingITS journey development-only. Neither source access nor the
pilot replaces independent event and ordinary-interval review.

The [single-driver transfer diagnostic](docs/reference/EVENTNET_V2_TRANSFER_01.md)
found no advantage over simple baselines. Keep both exposed recordings out
of independent evaluation. Prioritize matched, reviewed intervals over further
tuning of this forecast.

The maintainer authorized M7 wrap-up followed by M8 hardening on 2026-11-17,
superseding the earlier acceptance-before-M8 sequencing preference. The bounded
wrap-up is complete: `docs/exec-plans/active/M7_WRAPUP_HANDOFF.md`. M8 is the
current development milestone; M8.1 is complete at its bounded stationary scope in
`docs/exec-plans/active/M8_ANDROID_HARDENING.md`. M8.2's qualified baseline is
complete in `docs/exec-plans/active/M8_PERFORMANCE_BASELINE.md`.
Later numbered steps retain their approval gate.
**Stop before main distribution.** M8.10 publication/release assets, store
submission and external APK distribution are not authorized. The release hold is
recorded in `docs/reference/release-checklist.yaml`.

M7 is not formally complete. M7.4's v1 int8 rejection and M7.5's partial real-model
integration remain open/deferred, with all unaccepted production inference
disabled. The local neural narrator remains unavailable. M6.8 active-driver,
recovery, performance, vehicle and OEM acceptance carries forward; no live
Guardian operation is authorized by this handoff.

## P0 — M8.10 readiness checks and distribution hold

Pinned exported-file quality intake and the future routine-trip procedure pass
42 affected host tests, module smoke, repository checks and all four source CI
jobs 44090880412 (`1bb6bdf`). See `docs/reference/M7_HANDOFF_V1.md` and
`m7-wrapup-v1-result.json`.

1. Keep the verified candidate staged under the distribution hold. The
   [M8.10 readiness plan](docs/exec-plans/active/M8_RELEASE_READINESS.md)
   records the completed checks at the tested scope. Candidate signatures,
   privacy audits, checksums and APK inventory are verified. The 30-minute
   paired recorder and passive idle check passed. Optimization is deferred for
   a limited local-first preview. The licensed signed APKs and release materials
   are staged locally. The exact signed ARM64 candidate passed native offline
   clean install and screen-off recording on the Tecno. The original trip
   history was restored and verified. The exact staged x86-64 APK also passed
   a fresh offline recording and History smoke test. Resolve M7 acceptance and
   the carried field and release-scope decisions before publication. Keep
   publication held pending separate authorization. M8.9 is complete in
   `docs/exec-plans/active/M8_SIGNED_UPGRADE.md`. Signed x86_64 version 4002
   installed over 4001 and preserved the original trip, raw archive and settings.
   A new recording saved. All four source CI jobs 50512854737 (`426cc3c`) passed.
   The candidate APK set remains local under `build/release/m8.9-426cc3c/signed/`.
   M8.8 is complete in
   `docs/exec-plans/active/M8_CLEAN_INSTALL.md`. The signed x86_64 APK installed on
   a fresh API 37 emulator with 16 KiB pages. Offline accountless setup, Android
   permissions, screen-off recording, save and reopen after cold relaunch passed.
   The exact signed ARM64 builds also passed the offline install and upgrade
   smoke test under translation. The Tecno passed a native signed ARM64 clean
   install under M8.10. The signed upgrade on native ARM remains untested.
   M8.7 is complete in
   `docs/exec-plans/active/M8_SIGNED_APK_BUILD.md`: three clean-source local ABI
   APKs pass pinned v2/v3 signatures, checksums, payload/alignment checks and all
   three packaged privacy audits. All 40 local custody/APK tests and four source
   CI jobs 44343328446 (`6409795`) pass. Artifacts remain local in
   `build/release/m8.7-6409795/signed/`. No production APK upload.
   Signing-dependent provider acceptance remains untested. M8.6 is complete in
   `docs/exec-plans/active/M8_RELEASE_KEYSTORE_CUSTODY.md`: authorized local identity,
   actual TECNO byte readback/private-key proof and public certificate pin. All
   26 local custody tests/contracts and four source CI jobs 44335799328 (`0d3243f`)
   pass. Private keys/passwords stay outside Git; password recovery is attested
   and phone-folder sync/access remains unverified. No ordinary app replaced.
   M8.5 is complete in
   `docs/exec-plans/active/M8_FAILURE_UX_PASS.md`: GPS/save and settings-feedback
   repairs, corrupt-route reread and bounded cloud/queue guidance. Local analysis,
   636 Flutter tests, builds/contracts/policy and all four source CI jobs
   44277975977 (`3fab329`) pass, including eight Linux large-text captures.
   Actual device/OEM/keyboard, provider acceptance and hosted sync remain
   unverified; no ordinary app/data or recorder/scoring/schema change.
   M8.4 is complete in
   `docs/exec-plans/active/M8_DATABASE_UPGRADE_REHEARSAL.md`: atomic DDL/version
   repair `d7d2e18`, 23 populated/retry/refusal cases, 619 local Flutter tests,
   analysis/build/contracts and packaged policy pass. All four source CI jobs
   44267925802 pass, including Linux/Windows row-digest comparison. Schema stays4;
   existing mixed-file recovery, hot-WAL/power loss and signed APK upgrades remain
   outside this host rehearsal. M8.3 is complete in
   `docs/exec-plans/active/M8_PRIVACY_SECURITY_AUDIT.md`: backup/callback repairs,
   596 Flutter/601 native/nine Python tests, lint/builds and local/CI APK policy
   pass. All four source CI jobs 44244638894 (`711cb27`) pass, including actual
   PostgreSQL catalog/behavioral fixtures and nine negative audit probes.
   OEM/hosted limits remain in PRIVACY_SECURITY_AUDIT_V1.md.
   Retain high CPU (~41% one core), one-step coarse battery uncertainty, delivered
   ~200 Hz for 100 Hz requests, intermittent GNSS and idle suspend limits in
   `docs/reference/PERFORMANCE_BASELINE_V1.md`; long-duration/efficiency and OEM
   acceptance remain open. Ordinary installed app/data remain unchanged.
2. Keep the distribution hold and deferred acceptance ledger visible through M8.
   Passing software/build tests never waives physical or scientific gates.
3. GitHub private vulnerability reporting is enabled and verified.
   `SECURITY.md` directs researchers to the private report form. The actual
   candidate APKs passed the packaged backup and transfer checks.
4. The proposed tag targets licensed source `9c07cbb`, and the staged binary
   materials include Apache-2.0 and third-party notices. Use only the verified
   release set from `build/release/m8.10-9c07cbb/publication-materials/`.
5. Use the local invitation to onboard selected testers to the
   [private diagnostics email pilot](docs/reference/DIAGNOSTICS_EMAIL_PILOT_V1.md).
   The signed candidate's redacted export and synthetic email delivery passed.

## Pre-release recorder profiling follow-up

The [M8.10 readiness ledger](docs/reference/M8_RELEASE_READINESS_V1.md) records
about 40% of one core across a 30-minute unplugged run, with most cost on the IMU
and writer threads. Delivered motion was about 201 Hz against a 100 Hz request.
The two reruns finalized with about 101 Hz motion and zero GNSS fixes. Android
terminated the isolated QA process during idle on both attempts. The standalone
idle test confirmed forced QA wake-lock removal and 217 seconds of CPU suspend.
The passive method passed a separate 180-second Tecno trial with 140.368
seconds suspended. The paired Tecno recorder passed the strict screen-off
window. The revised 35-minute paired run passed recording and passive idle,
with a 26 ms handoff and 178.215 seconds suspended during the three-minute
idle window. It averaged 11.548% of one core at about 101 Hz per motion stream
with zero GNSS fixes. The [recorder decision](docs/reference/M8_RELEASE_READINESS_V1.md#recorder-release-decision)
defers optimization for a limited preview. Compare matched motion rates and
GNSS conditions in follow-up profiling. Preserve recorder-owned CPU wakefulness,
raw samples and quality flags across any optimization.

## M7 acceptance / future ordinary trip

Check the [December public dataset review](docs/reference/EVENTNET_PUBLIC_SEARCH_2026-12-23.md)
before reopening a source. For Q-Brake, first verify the driver-to-trip mapping,
phone sensor quality and whether reviewers independently verified normal and
strong-braking intervals. For BATON, the missing evidence includes reviewed
severity and continuous ordinary-driving exposure.

Follow `docs/reference/M7_FUTURE_ROUTINE_TRIP_V1.md` when the maintainer is ready.
One phone is sufficient; both mounted phones can supply per-device diagnostics.
No camera or staged maneuvers are required. Export each available private
`.tripdebug`, preserve its bytes and provide private build/mount/power/warning
notes. The new pinned aggregate inspector reports integrity and sensor quality;
it cannot establish event truth, calibration or cross-device clock alignment.

Treat a paired journey as one diagnostic session, never two independent drivers
or an untouched evaluation set. Preserve Tecno unreliable status and raw bias;
do not apply a fixed offset or infer good quality from Redmi status 3. Training
requires separate consent, source/native-feature admission, independent labels,
driver groups and frozen evaluation. Do not repeat the exhausted public shortlist
or tune against old observed test results. Before model promotion, satisfy the
retained calibration, false-severe/hour, subgroup, parity, efficiency and real
runtime/integration gates. Full details and prior source CI remain in the M7
acceptance follow-up, main M7 plan and handoff ledger.

## M6.8 carried-forward acceptance and prior evidence

The dated evidence below retains historical instructions; the current sequencing
decision above governs M7/M8. Existing live-operation review gates still apply.

The following evidence predates the current authorization unless stated
otherwise. Existing live-operation boundaries remain in force.

Desk-safe active-driver recovery review passed and is closed (2026-11-11):
three missing cross-component tests added, existing process-restart checks
retained, all eight reviewed-flow and 492 app native tests plus dependency suites
pass. Source `b2a3270` passes full CI 42967259142 (all three jobs, including
Flutter/native tests and debug/release builds). No runtime change was needed.
No live operation is authorized by these synthetic tests; active physical-driver
and mounted/vehicle gates stay open/deferred. Do not repeat closed receiver checks
or treat M7.1 authorization as Guardian acceptance. See
`docs/reference/GUARDIAN_DRIVER_RECOVERY_REVIEW.md`.

The reviewed Pixel terminal server-rejection/original-account recovery check
passed and is closed (2026-11-11). Its single action is spent: do not replay.
Ordinary builds, both original signed-in receivers, pairing and all recorder
files are restored/preserved. Final hosted 0/0/0/2/2/1/1, receiver roles 2/1/1,
both flags false, no worker file or active driver/recorder. Probe-only repair
`065fc8e` passes 21 targeted checks, all 474 Flutter tests and full CI 42674469155.
See `docs/reference/GUARDIAN_TERMINAL_REFRESH_CHECK.md` for exact evidence.

Remaining M6.8 work is active-driver lifecycle/cancellation/ingestion during
eligible recording, process/network recovery, performance and physical/OEM
validation. Mounted/vehicle work remains explicitly maintainer-deferred:
do not simulate mount acknowledgements on a desk. Any new live Auth
mutation or driver-capability test needs its own bounded review. Preserve the
accidental short trip and its private QA exclusion; do not reopen completed
receiver fault checks to manufacture additional validation.

The passive Pixel access-token rollover check passed after 43 minutes and is
closed (2026-11-09). The ordinary build, both original sign-ins and existing
receiver files are preserved; Pixel's authenticated pairing reload passes.
Tecno's 11,857 original files are unchanged. Its eight added chunks are a
maintainer-confirmed accidental short recording, preserved and privately
excluded from future QA selection; consult `.dart_tool/qa-ignored-trips.local.json`
without publishing its identifiers. Final hosted baseline is 0/0/0/2/2/1/1,
both flags false and no worker file. Twenty-one new checks, all 453 Flutter
tests, analysis, configured build and exact-source CI 42606731458 (`1e936e8`)
pass. No Auth-policy/network/clock change, sign-out, activation or send was used.
Remaining work is terminal server rejection/revocation, active-driver lifecycle
and physical/OEM validation; mounted/vehicle gates remain maintainer-deferred.
The current project has no terminal session timebox/inactivity timeout, so
waiting another hour cannot close a terminal-loss gate. Review a bounded scope
before any deliberate live Auth mutation; do not repeat completed fault checks.
See
`docs/reference/GUARDIAN_PASSIVE_REFRESH_CHECK.md`.

The desk-safe SDK refresh/expiry unit is closed: identity-stream diagnostics and
refresh feedback are repaired. Eleven new checks, all 432 Flutter tests, analysis,
configured build and full source CI 42601051068 pass. Ordinary updates/startup
preserve both signed-in receivers and Tecno's 11,857 recorder hashes. Hosted
baseline is 0/0/0/2/2/1/1; both functions remain disabled. Verified CI download
remedies preserve exact dependency bytes/metadata and existing repository policy.
See `docs/issues/2026-11-09_auth-refresh-identity-stream.md`. Natural hosted expiry
and active-driver cleanup remain separate gates requiring scoped review before
live Auth changes; mounted/vehicle validation stays deferred by the maintainer.
No live failure, alert, registration, recording or trip upload ran in this unit.

The 2026-11-08 interruption recovery is closed: both devices are authorized and
online, ordinary builds restored, both accounts signed in and hosted baseline
0/0/0/2/2/1/1. Tecno's expired receiver was reconciled after personal same-account
sign-in and restored by fresh personal consent; Auth-loss cause remains unknown.
All 11,857 recorder hashes and Pixel's registration are preserved. Both flags
remain false. See `docs/reference/GUARDIAN_RESUME_20261108.md`. The different-account
replacement/recovery check also passed and is closed (2026-11-09). Pixel's SDK
owner change cleared local authority and retained the server row. Ordinary third
account had no connections/alerts or registration; local Sign out preserved both
original device rows. Original-owner sign-in reconciled the old receiver without
auto-registering; fresh personal consent and ordinary-build restoration passed.
Both original accounts signed in, Tecno's trip/receiver hashes unchanged, final
baseline 0/0/0/2/2/1/1 and flags false. Sixteen new regressions, all 421 Flutter
tests, analysis/configured build and full source `4fb65f6` CI 42495776651 pass.
See `docs/reference/GUARDIAN_RECIPIENT_ACCOUNT_SWITCH_CHECK.md`. No live scope
remains active; natural Auth expiry, active driver and physical/OEM gates remain
unverified. Vehicle gates remain deferred.

The reviewed two-account single-alert/inbox test passed and is closed/cleaned
(2026-10-21); see `docs/reference/GUARDIAN_TWO_ACCOUNT_CHECK.md`. One Pixel receipt,
notice/tap, incoming/outgoing roles and recipient-only Open/viewed status passed.
Both flags are false, test worker retired/deleted and hosted baseline restored.
All trip files are preserved; Pixel's receiver vault changed for its expected
durable notice claim while its registration remains valid. Fixture source
`8ad6be0` passes full CI 39482359166. No new runtime/schema change.
The registered Pixel receiver sign-out/same-account recovery gate also passed;
see `docs/reference/GUARDIAN_RECIPIENT_LIFECYCLE_CHECK.md`. Explicit sign-out
removed the receiver; sign-in preserved pairing without automatic registration;
fresh user consent restored it. Ordinary pilot-off build, both signed-in accounts,
trip preservation and baseline 0/0/0/2/2/1/1 are verified. Both functions stayed
disabled; no alert ran. Forty-five targeted regressions and the pilot build pass.
The controlled Auth-loss/same-account reconciliation gate also passed on Pixel:
native cleanup retained its journal, normal sign-in revoked the old server row
without automatic registration, and fresh personal consent restored the receiver.
Ordinary pilot-off app and both signed-in accounts are restored. See
`docs/reference/GUARDIAN_RECIPIENT_AUTH_LOSS_CHECK.md`. Ten new tests, all 405
Flutter tests, analysis and configured build pass. Source `2f200f1` passes full
CI 39584283376. This single-check live scope is closed. Hosted
counts remain 0/0/0/2/2/1/1, both flags false and Tecno's trip/receiver hashes
unchanged. The separately approved failed-network cleanup check also passed:
`docs/reference/GUARDIAN_RECIPIENT_OFFLINE_CHECK.md`. One offline Sign out
cancelled with Auth/registration retained and original network restored; one
online retry revoked the receiver. Same-account sign-in did not auto-register;
fresh personal consent restored it and the ordinary pilot-off build. Final
baseline is 0/0/0/2/2/1/1, both flags false, Pixel signed in and no worker file.
Tecno's 11,857 recorder files and receiver bytes are unchanged; its final UI
remained locked, so final Account rendering was not reverified. Thirteen operator
tests and 45 cleanup regressions pass; source `2dc7198` passes full CI 39613840508.
This scope is closed; do not repeat its network/Auth mutations from that approval.
Natural Auth expiry and physical registered-device reliability remain unverified
by these emulator checks. Review a separate bounded scope
before any new live account mutation; do not reopen the completed fault injection.
Retain the remaining mounted review, active recording/calibration,
cancellation/ingestion and physical reliability checklist for the maintainer.
Vehicle tests remain explicitly deferred; do not start them or M7 from this
synthetic integration result. M6.8 stays incomplete.

Review clarity now explains the missing Confirm prerequisite and the actual
vehicle-mount requirement, with consistent pilot status/pairing limits. All 395
Flutter tests, analysis, configured pilot-off build and repository checks pass.
Source `37906dc` passes full CI 39296488417, closing this bounded UI correction.
No live review or backend change. Retain the deferred mounted/vehicle checklist
for the maintainer; remaining active-device and delivery gates stay open.

Five new synthetic integration tests join reviewed activation, recording
callbacks, outbox, cancellation and scheduled fake handoff. All 489 app native
tests plus dependency suites and repository checks pass. Source `cd00629` passes
full CI 39293105212, closing this bounded coverage unit. No phone or production
changes. Deferred mounted/vehicle checks remain open for the maintainer.

Sending review v1 now has a separate default-off debug pilot, fresh versioned
acknowledgement and native exact-activation/package guards. Existing evaluation
reviews cannot send. All 484 native app/390 Flutter tests, analysis, app lint,
configured pilot-off builds and repository checks pass. The isolated physical
review/reopening/Stop proof passes without a server session or transport, with
all recorder/receiver hashes preserved. Source `9835ad4` passes full CI 39147698943,
closing this bounded review gate. The approved idle live check observed one
session then exact Stop/revocation (0 → 1 → 0), with zero events/deliveries and
two unexpired receivers. The user clarified the phone was on a desk; do not
count this as mounted consent or driving validation. Ordinary pilot-off build,
saved sign-in and all recorder/receiver hashes are restored/preserved. Synthetic
cross-component checks with fake transport are now verified above. The maintainer
deferred the correctly mounted vehicle review and driving tests on 2026-10-19;
retain them for later.
Synthetic desk checks cannot validate calibration or road reliability.
Active recording, cancellation and physical delivery reliability remain open;
the synthetic two-account inbox gate is now verified above. Both backend flags
remain false. No recording or trip upload occurred.

The serialized one-shot Android host was initially attached behind a fixed false
sending gate. Its worker removes cancelled timer entries immediately; the new
queue regression detects the old behavior. All 479 native app and 384 Flutter tests, analysis, app lint,
configured builds and repository validation pass. The scoped Tecno proof
completes real-clock cancellation timing without recorder/watchdog involvement,
then uses a fake completion only; recorder/receiver hashes remain unchanged.
Final source `a23601f` passes full CI 39140377015, closing this bounded scheduler
integration and queue cleanup. The new sending-review integration is recorded
above; next request concrete review for hosted
activation/Stop and network/lifecycle validation. No live ingest is authorized
by the existing review saying sending is unavailable. Active recording and
physical two-account reliability remain open.

Local cancellation controls and observed-notice eligibility now pass 459 native
app/384 Flutter tests, analysis, app lint, configured builds and repository checks.
The isolated physical notification/action-denial/full-window/cancellation proof
passes, preserving all 11,857 recorder hashes, the receiver vault and saved sign-in.
The driver pilot remains default-off; the following disabled scheduler integration is recorded above.
Full exact-source CI 39039569866 passes for `8d346aa`, closing this bounded unit.
Serialized dispatch scheduling now uses offer maturity and retry timing, with
permit invalidation before owner/Stop changes and bounded separate IO. Renewed sending consent, reviewed
hosted activation/Stop and active physical/two-account reliability remain open.

Cleanup-ID retention now has a durable lifetime reservation plus guarded outbox
mutations and readable-legacy adoption. The destructive-write regression failed
before repair and passes afterward; nine new encrypted-store cases, all 438
native app and 377 Flutter tests, dependency suites, lint and configured debug
build pass. The scoped physical Keystore loss/reopening proof passes; all 11,857
recorder files and the receiver vault are unchanged, and saved sign-in remains.
Full exact-source CI 39036370579 passes for `6e4b50d`, closing this bounded repair.
Cancellation controls/notification and eligibility proof are recorded above;
serialized Android dispatch scheduling and owner/Stop invalidation follow. Physical storage fault
injection, reviewed live activation/Stop and physical reliability remain open.

Dormant dispatch coordination now passes 20 new synthetic tests and all 429
native app tests, dependency suites, app lint and a debug build. No Android runtime
caller or timer is connected. Full exact-source CI 39034069372 passes for
`3184303`, closing this bounded unit. Next add cancellation controls/notification
and eligibility proof, then attach serialized dispatch scheduling with explicit
owner/Stop invalidation and bounded IO. The cleanup retention repair above covers
destructive vault-write failures synthetically; a dispatch failure flag does not prove hosted revocation.
Reviewed live activation and physical reliability remain later gates.

The dormant minimized-ingest adapter now passes 11 synthetic regressions and
all 409 native app tests, dependency suites, app lint and a debug build. It has
no runtime caller and adds no network activity. Full exact-source CI
39014126703 passes for `ba4df40`, closing this prerequisite. Next connect
serialized reservations/live authority checks to a separate bounded
network worker and add pre-handoff event cancellation controls/notification.
Those runtime, live-device and physical reliability gates remain open.

Driver Review/Stop controls now have a separate default-false debug pilot and
376 passing Flutter tests, clean analysis and a configured pilot-off build.
Per-review cancellation covers background/navigation/account races through
foreground acceptance of the commit result; exact cleanup remains journaled on
failure. Normal/release and installed builds keep controls hidden. Both device
updates preserve recorder/receiver data and no driver session was activated.
Full exact-source CI 39012717528 passes for `14ce8af`, closing this bounded
unit. Next: the minimized outbox sender and pre-handoff event cancellation UI,
then reviewed live pilot activation/revoke, active recording and two-account
delivery. Sending stays off.

Driver account teardown now journals retained lease identities on owner loss,
expiry/reboot/rollback, including background recovery. Recipient cleanup failure
still attempts driver teardown. Explicit sign-out stops/reconciles the driver
before recipient cleanup and Auth removal; failure retains Auth for retry.
All 351 Flutter and 394 native tests, analysis, app lint, configured build and
isolated physical owner-loss Keystore proof pass. Recorder and receiver data are
preserved on both devices. Durable-stop source CI 38427561887 passes (`1647f3f`).
The approved driver revision migration is deployed and passes all 13 local SQL suites,
legacy-session upgrade preservation and atomic deployment-bundle checks. It
adds an owner-only revision fence for delayed activation and makes legacy v1
cleanup-only. Full source CI 38603573947 (`b301544`) and all four hosted atomic
deployment/rollback checks pass; both functions remain disabled. Durable proposal
reservations and the v2 client now pass 362 Flutter/398 native tests, analysis,
app lint, configured build and isolated physical restart/late-commit proof. Exact
recorder/receiver preservation and saved sign-in/pairing pass on both updated
devices; local driver monitoring remains off. No real hosted activation/revoke
was exercised. Full source CI 38926552436 passes for `a3bde81`, closing this
bounded unit. The following gated Review/Stop work is recorded above; minimized
sender and event-cancellation integration remain next, followed by live
hosted cleanup, active recording and two-account delivery. Guardian sending
stays disabled during implementation. Pixel supports account/pairing and receiver
tests; it does not close the second physical phone reliability gate.

Local driver status and process-restart disclosure now have a production route,
with no activation or send control. All 340 Flutter tests, 375 app native tests,
dependency suites, analysis, app lint, configured build and inactive physical
check/background clearing/data preservation pass. Full source CI 38135386431
passes for `dae26e7`, closing this bounded unit. Integrate consent/cancellation
and the minimized sender; active-device and two-phone gates remain. The maintainer
has selected Tecno Pova 5 Pro plus the existing Pixel_10 emulator for two-account
pairing setup after Redmi Note 9 blocked USB installation/input. The Google Play
API-37 emulator signed in through a different email-link account, saved a private
profile, accepted the reviewed invite and shows the paired state after the Tecno
confirmation. Pixel Guardian notice registration now requests Android permission
after separate consent; the retest passed locally and the hosted count shows two
unexpired devices. Google OAuth is not implemented. Emulator checks do not close
physical-device reliability gates. Keep alert sending disabled while integrating
the remaining driver activation/cancellation and minimized sender controls.

The native recorder sidecar bounded integration passes: account/lease/handle
gates, unchanged offer-only samples, encrypted cooldown/event insertion and
Guardian-only failure cleanup. All 371 native tests (14 new integration cases),
lint, configured debug build and repository checks pass. Inactive physical update
opens signed in, preserves all 11,857 recorder file hashes and the recipient vault,
and leaves driver authority absent. Full source CI 38133415539 passes (`98f9a49`). Next expose
driver activation, monitoring/cancellation state and bounded sender integration;
active recorder/performance and two-phone checks remain. ADR-0029 requires fresh
driver activation after full process death; restored lease presence is not active
monitoring. Both production functions remain disabled.

Actual duplicate suppression now passes with 871–875 (2026-10-11 local):
two receipts, one first notice/tap, background restart, second claim refused,
unchanged encrypted vault and no recreated notice. The future-start six-minute
lease and >300-second launch headroom passed; full source CI 38068318083 is green.
Both functions disabled, worker retired/deleted, approved cleanup and final counts
0/1/1/0/0 pass. Server expiry after queuing also passes with 881–885: one offline
provider acceptance, guarded event expiry, then callback/receipt response rejection,
unchanged vault and no notice. Flags false, worker retired/deleted, network 1/0/0,
approved cleanup and final counts 0/1/1/0/0 pass. Disconnect after queuing passes
with 901–905: one offline acceptance, guarded audited closure/revision 2, callback
response rejection, unchanged vault and no notice. Flags disabled, worker retired,
network restored and approved cleanup/final counts 0/1/1/0/0 pass. Proceed with
recorder/driver-activation integration; second phone is needed later for the
two-account end-to-end gate. Natural
FCM TTL expiry, long outages and Doze remain unverified. Disconnect attempt 891–895
stopped before enabling or sending because credential setup consumed launch
headroom. Zero attempts, worker retirement and approved cleanup pass. Replacement
901–905 is prepared with seven ID/path-only reverse checks and helper syntax
passing. Worker setup before staging preserved the two-minute future start and
>300-second reserve; that replacement subsequently passed as recorded above.

The earlier operator attempts below describe superseded gates and their repairs.

Automatic processing-window expiry is deployed and hosted proof passes.
The 831–835 enable window overran after approval-service
usage rejection stopped dispatch launch; on 2026-10-10 both flags were closed,
zero attempts verified and approved cleanup completed (0/1/1/0/0). Worker retired,
local file removed, real registration retained. The source finite-window repair
passes 35 Node/Deno function tests, lint/type checks, two deployment-bundle tests
and existing operator gates.
Full source CI 38058389131 (`09089ac`) passes all jobs. Reviewed disabled
deployment completed on 2026-10-10. The reviewed three-minute malformed-request
window passes active 400 and expired 503 for both endpoints with flags still true.
Both flags are restored false, the worker is retired/deleted and the window is
expired. No send or fixture occurred. Pair 841–845 subsequently stopped before
job creation because the temporary wrapper reparsed JSON UTC objects as local
time. Zero attempts verified; flags disabled, worker retired/deleted and approved
fixture cleanup passed. The versioned operator now supports strict `-ContextPath`;
37 local PowerShell checks and twelve phone/probe tests pass. Full source CI
38065895016 (`17d7fb7`) passes all jobs. Recheck first-phone readiness and review
a fresh actual duplicate pair under mandatory server expiry. Do not use the old
timestamp-parsing wrapper. Pair 851–855 passed its first phone phase and guarded
requeue, but its confirmation arrived after the 45-second handoff; only one send
occurred. Flags/worker/USB wake are restored and approved cleanup/counts pass.
The configurable handoff defaults to 45 seconds, permits an explicit maximum of
90 and ends earlier when existing send/shutdown budgets require it. All 51
PowerShell and twelve phone/probe checks pass. Full repair CI 38068318083
(`ee81423`) passes all jobs. Review a replacement live pair with the bounded
longer handoff after fresh phone/backend checks. Pair 861–865 subsequently passed
its first phone phase, but a 90-second approval-checker timeout consumed window
time. The remaining 167.8 seconds shortened its gate to about three seconds;
no requeue or second send occurred. Flags/worker/USB wake and approved cleanup
are closed; final counts are 0/1/1/0/0. Prepare a reviewed future start under the
existing six-minute server interval and require >300 seconds of event/window
headroom before launching a replacement. Abort without sending if tooling stalls.
Those attempts did not establish duplicate suppression; 871–875 subsequently
passed it as recorded above. Expiry/disconnect, recorder and two-phone gates remain.

1. M6.7 pairing, account/revision guards, permissions, blocking and transient invite handling are implemented. All 273 Flutter tests, local SQL suites, analysis and debug/release builds pass.
2. The approved production migration and rollback-only synthetic tests pass; all four deployment checks are true and no fixtures remain.
3. The final app update preserves 7,546 raw files / 59,570 KiB. All GitHub CI gates pass in run 36265444147 for `d8b3823`. Physical inert opening, live reload, defaults and cancelled invite review pass. Sign-in is preserved; no real invitation, alert or trip upload was created. M6.7 is complete. M6.8 was subsequently authorized.

4. The isolated experimental evaluator/lifecycle and optional Firebase adapter pass 253 native tests, builds and physical inert-startup QA. Complete consent, durable persistence, recorder integration and background push before enabling it. Firebase `traelyx-e28ff` exists under `atrx07` on Spark with the Android app registered and FCM v1 enabled. The verified client config is staged at `.dart_tool/firebase/google-services.json` and Git-ignored; the restricted backend sender credential is installed. See the active plan for delivery/privacy gates.

The M6.8 server draft now passes local SQL suites for owner/device capabilities,
current permissions, deduplication, quota/expiry, retry exhaustion and revocation.
Approved production deployment and rollback-only hosted checks pass (all four
true); implementation CI run 36317565469 is green. Native encrypted outbox
storage passes 264 tests and isolated physical Keystore QA. Connect it to consent
UI, recorder integration and Edge/FCM dispatch; those remain pending. Firebase client CI run 36316643251 is green; no registrations or
alerts have been sent.

The explicit-load alert inbox and guarded opening are implemented and pass 20
Guardian tests, analysis and a configured debug build. Physical screen/hosted
empty reload passes after restoring phone connectivity. Requests have a bounded
20-second timeout. Continue native consent activation/account teardown and
dispatch integration. No push or driver activation is enabled by the inbox. The two-stage
native activation coordinator passes 275 native tests and a configured debug
build; connect it to Auth/bridge/consent and recording before exposing activation.

The approved retry-worker migration `20260927020000_guardian_dispatch_worker.sql`
is deployed after green CI run 36334866638 (`85ece8f`). All eight local SQL suites
and the exact production rollback-fixture bundle pass, with all four checks true.
The isolated Edge/FCM adapter passes 18 synthetic Deno tests and full CI run
36336437458. Its deployed function remains disabled; hosted missing-secret and
valid-secret calls returned 401 and 503 without claiming or sending. A dedicated
one-permission Google sender exists. Its replacement key was installed in
Supabase Edge secrets on 2026-10-03 with a matching hosted digest. The
temporary local file and scoped Supabase token were removed, and inherited
Google key-creation enforcement and original organization access were restored.
Both functions remain disabled; live OAuth and delivery are untested. See
`docs/reference/GUARDIAN_DISPATCH_SETUP.md`. Scheduler setup,
native Auth/consent/recorder integration and physical end-to-end delivery
remain required.

The separate capability Edge function passes eleven local Deno tests and fixed
RPC/response checks, plus full CI run 36572524947. After concrete production
approval, it was deployed with processing disabled and its own legacy JWT gate
off. A direct unauthenticated synthetic POST returned 503 `capability_disabled`.
Native activation, registration and synthetic receipt still precede any enable.
See `docs/reference/GUARDIAN_CAPABILITY_SETUP.md`.

The isolated signed-in recipient device RPC gateway now passes adversarial
account-race and contract tests, the 302-test Flutter suite, analysis and a
configured debug build. Its registration path still has no caller; explicit
sign-out now uses its revocation path. Next bind recipient consent
to encrypted native device state and Firebase token registration, with fail-closed
account-change cleanup, before wiring the receiver or enabling delivery.

The separate native recipient receipt vault now passes seven focused tests and
an isolated physical Keystore proof, with no production caller or device row.
The dormant native coordinator/bridge and Flutter owner port now erase local
recipient authority on account change/sign-out; scoped physical and production
channel probes pass with the normal app restored. Next connect the short-lived
recipient review, signed-in server gateway and opt-in Firebase token lifecycle;
revoke the server device and delete the provider token on account change/opt-out
before any receiver or notification is enabled.

The dormant Firebase adapter now has a durable, account-free cleanup marker
before token acquisition and explicit restart-safe token/installation deletion.
Native tests, lint, configured build and scoped first-phone proof pass without
requesting a token. Provider cleanup is now attached to native owner changes;
complete the consented register/revoke transaction with the guarded server RPC;
the second phone is needed only for later two-account delivery validation.

Native owner binding now waits for marker-aware Firebase deletion when leaving
an opted-in owner, while preserving a valid same-owner restart. Tests cover
switching, failed deletion, orphaned state and timeout; the first-phone startup
remains inert. Explicit sign-out revocation is addressed below; unexpected
Auth-loss reconciliation and the reviewed opt-in transaction remain pending.

Explicit sign-out now revokes a stored recipient device through the signed-in
server RPC before native cleanup and Auth release. Offline revocation cancels
sign-out; a later local deletion retry does not repeat a confirmed server
revoke. Concurrent sign-out and account replacement fail closed. All 311 Flutter
tests, analysis, configured build and first-phone inert
startup pass. Next solve unexpected Auth-loss reconciliation and the reviewed
opt-in transaction before any production device can register or receive push.

An isolated encrypted native revoke journal now preserves only exact server-row
IDs for a later same-owner retry after unexpected Auth loss. Bounded capacity,
restart/tamper behavior, Android lint, configured build and a first-phone proof
pass. Native account-change capture is now connected below; guarded signed-in
reconciliation is still missing. No device registration or token was requested.
Native owner cleanup now writes the journal before erasing a receipt; failed
writes deny rebinding, and replacement receipts also retain the previous row
identity. First-phone proofs and CI pass. Same-owner signed-in server
reconciliation and exact ticket confirmation are now wired; finish full gates
and full CI passed. The dormant pre-registration bridge now reserves an exact
revoke ticket before future token acquisition; same-owner retry cleans up a
matching local receipt after server confirmation. Finish full gates and validate
a hosted synthetic row before considering any real opt-in. No production token
or device row exists.
The native receipt commit now requires that exact reservation and denies
overwriting an existing receipt. Full CI passed. A dormant reviewed-consent
transaction now sequences ticket reservation, injected token acquisition,
guarded server registration and local receipt commit with failure cleanup.
Full CI passed. The dormant native token adapter requires that exact reservation
and rechecks it after Firebase responds. A foreground status/review/withdrawal
UI is wired but opt-in remains paused in normal builds. Full CI passed. A
rollback-only recipient fixture passed CI, and the maintainer reported all
three hosted registration/retry/withdrawal checks true with no error. The
debug-only pilot APK and full CI pass. A separately consented first-phone
opt-in and withdrawal passed app/local checks; the maintainer reported hosted
device counts moving from 1/1 to 0/0. Browser control prevented direct SQL
observation. Next validate guarded alert processing and receiver behavior
before two-phone delivery. A dormant native incoming-push preflight now denies
messages without a matching local recipient receipt; server permission,
notification and receipt handling remain unwired. Both Edge functions and
actual sending remain off.

A dormant Android activation bridge serializes encrypted-vault calls on one
process worker and checks the current boot count. Flutter Auth now binds the
local owner on startup/account changes, and sign-out requires local cleanup.
Native and all 284 Flutter tests, analysis, Android lint and the debug APK
build pass; source CI run 36583140285 is green. A configured, data-preserving
physical update and cold launch preserved sign-in and local trip history, with
Guardian still inactive. Next implement explicit driver consent and
server-confirmed activation before attaching the recorder or enabling dispatch.
Physical account switching and background behavior remain unverified.

The Auth decorator briefly made six optional cloud providers unavailable
because they required the concrete Supabase gateway type. A delegated optional
client source fixes their provider graph. All 286 Flutter tests, analysis and a
configured APK pass; a data-preserving phone update completed Guardian's
read-only hosted reload with sign-in and local history intact. Full source CI
run 36743035626 passed. Continue the activation UI; physical account-switch
behavior remains open.

The dormant two-stage Flutter activation service now validates the signed-in
server lease before a local encrypted commit and fails closed on owner changes.
Six synthetic tests, all 292 Flutter tests, analysis, a debug APK and full CI
run 36747071540 pass. It has no UI caller or recorder hook. An isolated physical
proof passed native `begin`/`commit`/`disable` against a temporary encrypted
vault with no server call; full CI run 36750081398 passed. A separate physical
alternate-entrypoint probe passed production Flutter-to-Android binding,
proposal/abort, synthetic local commit, active snapshot and disable without a
server call. The normal configured app was restored with sign-in and the
recovered trip present; Guardian remains inactive. Connect explicit
mount/forward-axis consent, then validate hosted confirmation before attaching
recording. An old server session
may live until its eight-hour expiry if a late request cannot be revoked; local
authority remains unavailable.

A dormant review dialog now collects a selected device-forward axis and three
separate confirmations for a rigid mount, detection limits and limited sharing.
The activation service rejects incomplete, stale or future review before native
proposal. All 294 Flutter tests, analysis and a configured debug build pass.
Full CI run 36861945539 passed.
It is not connected to the Guardian screen or server yet; add an honest
activation control only after recipient opt-in and delivery gates are ready.

A separate dormant recipient notification review now requires acknowledgement
of experimental detection/delivery limits and Firebase registration disclosure.
It returns only short-lived foreground consent; it does not initialize Firebase
or register a device. All 296 Flutter tests, analysis and a configured debug
build pass. Next connect account-bound recipient opt-in to native token lifecycle
and guarded server registration, then validate account switching, background
receipt and revocation before exposing the control.

An isolated Android parser rejects push envelopes outside the exact
data-only version-1 contract; the full native unit suite passes. The native
preflight checks local registration, and a bounded receiver now requires a positive
server receipt plus a second local check before generic notification text.
The first phone opens after a data-preserving default-off update with its
withdrawn registration absent. Fixed data-free notice routing passed cold and
warm first-phone link checks and the signed-out widget gate; it does not reload
or acknowledge alerts. Next verify cold-process FCM callback behavior, negative
and positive hosted receipt paths, background/lock-screen copy and actual
notice taps with synthetic delivery before enabling Guardian processing or
using the second phone. Both Edge functions remain disabled.

The approved capability-only hosted denial window passed all seven checks on
2026-10-05. The flag was restored to explicit false, its digest verified, and
every POST again returned 503; all four Guardian state tables were directly
counted empty before and after. Durable duplicate claims and deterministic
receiver lifecycle checks now pass all 351 native tests, Android lint, a
configured default-off APK and the isolated first-phone Keystore proof.
Recipient plaintext v2 reads v1 and keeps up to 1,024 encrypted delivery IDs
without eviction; a failed display after claim can suppress a notice (ADR-0027).
Next validate actual cold-process FCM callback and controlled synthetic
receipt/notification behavior before positive two-phone delivery. Routine
ingestion, dispatch, recorder monitoring and second-phone delivery remain gated.

Both duplicate-claim source CI runs passed (37319268272 / 37319919712).
The maintainer freshly registered the first phone on the review pilot; app/local
checks and a direct hosted aggregate verify 1 device/1 unexpired device, with
zero sessions/events/deliveries and both function flags false. The next narrower
gate is the isolated positive receipt/retry check in
`docs/reference/GUARDIAN_RECEIPT_CHECK.md`: its staging/cleanup scripts pass all
ten local SQL suites and negative guards, and the phone probe compiles.
The concrete production window and cleanup were approved. The first attempt
found an Android regex initialization failure before HTTPS, then closed and
cleaned safely. The literal-brace repair passes 352 native tests, lint/build,
repository checks and the physical Android contract proof. Full repair source
CI run 37479031254 (`94eadff`) passed, then the approved hosted receipt and
idempotent retry passed on the first phone. Hosted `device_received` was
confirmed; local authority stayed unchanged and Firebase inactive. The window
was closed, synthetic records removed, and final counts were 0/1/1/0/0 with
both flags false. Sign-in and registration remain intact.
The approved first-phone background FCM send/notice/tap checks passed on
2026-10-06; see `docs/reference/GUARDIAN_PUSH_CHECK.md`. Each of two separately
authorized windows sent once: the maintainer cleared the first notice before
tap and explicitly requested the repeat with fresh synthetic IDs. Provider
acceptance, hosted receipt, generic/private notice and actual tap to unloaded
Guardian pass; tap did not acknowledge details viewed. Both flags are false,
both fixtures removed, temporary worker values retired and files deleted.
Final counts 0/1/1/0/0; sign-in and registration preserved. Full source CI
37484921020 (`76c02a7`) passes all jobs, eleven SQL suites and four probe tests;
352 native tests pass. The subsequent approved cold-process window with fresh
IDs 711–715 also passed: process absent/not force-stopped immediately before
one send, then hosted receipt, generic notice and actual tap to unloaded
Guardian without a viewed acknowledgement. Both functions closed at 16:07:27
UTC; disabled probes, worker retirement and cleanup pass. Final counts remain
0/1/1/0/0 with saved sign-in/registration preserved. Next verify
expiry/revocation and actual duplicate FCM under concrete reviewed windows,
then recorder hookup and two-phone gates. No second phone is needed yet;
routine sending remains disabled. No M7 work is authorized.
The reviewed locked/offline pair in `GUARDIAN_RECEIVER_CHECK.md` passed on
2026-10-07: one send and receipt per case, actual tap to unloaded Guardian and
no viewed acknowledgement. Copy was hidden until unlock. An initial offline
preflight aborted without sending; the corrected bounded-disconnect check passed
with a fresh fixture. Both functions are false and network settings restored.
Worker retirement/old-value 401/local deletion and both synthetic cleanups pass;
final hosted counts are 0/1/1/0/0. Fresh changed-phone checks confirm retained
sign-in/native registration, no recorder and reviewed network settings. Next review
expiry/revocation and actual duplicate FCM, then recorder integration and the
two-phone gates. The second phone is not needed yet.
The concrete follow-up `GUARDIAN_REJECTION_CHECK.md` proposes four sends across
duplicate-after-dismissal/restart, synthetic server expiry after queuing, and
guarded driver disconnect after queuing. Exact-marker SQL controls and the new
isolated regression suite pass full CI 37646111095 (`6734a3b`), including all
twelve SQL suites and app/native/build gates. Ignored copies reverse-verify and
bounded offline-hold helper syntax passes. The reviewed duplicate window sent its
first message successfully, but the fixture expired before requeue; no second send
occurred. Both flags are false, the worker retired and cleanup verified with
0/1/1/0/0. Review a fresh-ID contiguous two-send window within the existing event
lifetime, preserving durable claims; actual duplicate suppression is unverified.
Expiry/disconnect need separate review and reliable callback evidence.
Require specific hosted review before any new enable/send/control/network
change; both functions remain disabled and no temporary worker is active locally.
Replacement fixture 771–775 received once but had no observed notice or vault change;
the duplicate phase was aborted and cleanup/worker retirement verified on 2026-10-08.
Data-free debug receiver tracing passes 357 native tests, lint, configured build
and data-preserving signed-in startup. Full source CI 37803704159 (`4aecd2e`)
passes every job. A reviewed single diagnostic message 781–785 subsequently passed
callback/receipt/claim/post stages, one Android notice, hosted attempts=1/not viewed,
and actual notice tap to signed-in Guardian. Both flags are false; worker retirement
and approved synthetic cleanup pass with final counts 0/1/1/0/0. The prior missing
notice did not reproduce;
receipt-response failure remains a hypothesis, with no confirmed cause or fix.
The 791–795 repeat also stopped after its successful first receipt/notice/tap:
the guarded requeue refused because the existing lifetime buffer had elapsed.
Both flags are false, the worker retirement and approved cleanup are verified
on 2026-10-09; final hosted counts 0/1/1/0/0. Actual duplicate suppression is pending.
Use the bounded `tool/guardian_duplicate_phone.mjs` operator helper to batch the
first phone transition immediately after the confirmed send, then perform the
unchanged guarded requeue and one duplicate send. Twelve operator tests and
physical read-only preflight pass; its first live phase passes with 811–815 below.
Require source CI, a fresh-ID pair review and action-time enable confirmation
before running those live phases. Preserve durable claims and the existing event,
requeue and enable limits. Expiry/disconnect, recorder and two-phone gates follow;
the second phone is not needed yet.
Full source CI 37944918981 (`16cf9a5`) now passes all jobs. Fresh 801–805 ignored
stage/control/cleanup copies reverse-verify as UUID-only substitutions. That
approved pair sent its first message, with positive receiver/notice/hosted receipt
checks. The operator phase aborted; both flags closed 14:52:35 UTC, worker retired
14:55:42 with digest/401/local deletion verified. No requeue or second send.
The helper's notification parser rejected raw Windows CRLF; normalization and
static failure codes pass twelve operator tests/syntax. The corrected parser
reads the real notice; a later full helper attempt lacked trace observations and
is not a live helper pass. Manual existing-notice tap after closure opens unloaded
Guardian. Action-time-approved 801–805 cleanup passes; final hosted counts are
0/1/1/0/0 and zero synthetic notices remain. Full repair source CI 37949413443
(`77dd2c1`) passes every job; the separate local operator-tag timestamp check
passes. The corrected 811–815 pair subsequently passes the full first helper
phase and one guarded requeue. Operator latency exhausted the buffers before
the second invocation; hosted attempts remain one. Both flags closed at
15:38:30 UTC; worker retirement at 15:46:58 passes digest/401/local deletion.
Approved marker cleanup and final counts 0/1/1/0/0 pass. USB wake setting is
restored and physical read-only readiness passes. Duplicate suppression remains
unverified. The bounded `tool/guardian_duplicate_pair.ps1` bridge waits at most
45 seconds for the browser's exact verified-requeue signal, then starts the
duplicate phase immediately; 23 local gate checks and twelve existing operator
tests pass. Full source CI 37956582373 (`223cc48`) passes every job. Obtain
fresh-ID pair review and action-time enable confirmation before its live use.
The approved 821–825 bridge pair expired while awaiting enable approval. Hosted
attempts remain zero; no enable, requeue, send or bridge Run occurred. Worker
retirement at 16:37:37 UTC passes digest/401/local deletion. Approved marker
cleanup and final counts 0/1/1/0/0 pass, USB wake setting remains 0. No fixture,
temporary local worker or enable window is active. Prepare a fresh pair review
and the exact enable form before starting the short-lived fixture. After approval,
stage under disabled flags, verify hosted lifetime and apply the approved enable
immediately. Preserve the first-notice guard, native claims and all existing
lifetime/security limits; second phone is still not needed.
Preparation source CI run 37331996250 (`fd139db`) passed every job. The test
runner was installed; the receipt-only gate now passes.

## P1 — Preserve M5 boundaries

1. Keep `.tripdebug` precise-private and the redacted summary separately versioned, local-only, and free of route, raw samples, identifiers, and wall-clock time.
2. Keep retention non-automatic and deletion user-directed, consequence-labeled, recorder-safe, and fail-closed.
3. Keep the Tecno LH8n +0.03 g Z-axis bias as fixture calibration context only; do not add a production phone-specific offset.

## P2 — Analysis foundation

1. Keep M4.1–M4.7 contracts as versioned synthetic baselines until controlled/field fixtures justify new versions.
2. Preserve M3 raw/derived version provenance through later event, scoring, baseline, and explanation outputs.

## Blocked / deferred

- Production ML training is blocked on stable telemetry schema + sufficient data.
- OBD-II, navigation, iOS, and advanced local LLM features are explicitly post-MVP unless scope is changed by the maintainer.
