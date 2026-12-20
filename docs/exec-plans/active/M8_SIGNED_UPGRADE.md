# Execution Plan — M8.9 signed upgrade

**Status:** Complete — offline signed x86_64 upgrade verified
**Owner:** agent/maintainer
**Milestone:** M8.9
**Started / last updated:** 2026-12-19

## Scope

Upgrade the retained, populated M8.8 QA installation of the signed x86_64 APK.
Build-number 2 advances Android's split version code from 4001 to 4002 with the
same package and production certificate. Version name stays 0.1.0. The APK
operator derives the expected version from committed pubspec.yaml and keeps
M8.7 artifacts intact. Use the existing private local password prompt.

Read the release signing spec, signed APK workflow, M8.8 result, M8.4 database
rehearsal and Android emulator workflow. Keep the test offline and accountless.
Leave the physical phone and the maintainer's own Pixel AVD untouched.

## Validation

- [x] Verify release version checks, existing signing fixture tests, contracts and source CI.
- [x] Build and verify the new signed candidate with the pinned identity.
- [x] Capture pre-upgrade package identity, permissions, local trips, raw export and a nondefault preference.
- [x] Install in place, confirm higher version and recheck original trip/export and settings.
- [x] Verify a new recording can save after upgrading and record limits.
- [x] Synchronize status and roadmap for the completion commit. Verify remote main before reporting.

## Device and build evidence

The `426cc3c` source checkpoint changes the build number and the local signing
operator's version check. All 40 signing and custody tests and repository contracts
pass locally. The unsigned build passed all three ABI checks. After the maintainer
entered the password in the masked local prompt, all three signed APKs passed
pinned v2/v3 verification, SHA-256 and packaged privacy audits. Local public
client configuration hashes match M8.7. Artifacts remain in
`build/release/m8.9-426cc3c/signed/`.

On the retained M8.8 emulator, the signed upgrade 4001 → 4002 preserved app UID,
first install time, permissions, the nondefault **Forever** retention setting and
the completed trip. The original trip reopened with verified evidence, and its
re-export matched the complete original 80-chunk archive byte for byte. A new
16-second offline test trip saved, leaving both trips visible in History. The
test used the result screen's Back to Trips control because the Trips tab opened
its current detail stack. The recorder stopped, the checked log buffers showed
no app crash or ANR, and the QA emulator was shut down. See the
[aggregate result](../../reference/m8-signed-upgrade-v1-result.json).

All four [source CI jobs](https://github.com/atrx07/Traelyx/actions/runs/50512854737)
passed for `426cc3c`, including the release build, packaged privacy audit and
unsigned split checks at the new version codes.

The build changed no runtime features or schema. On-device QA covers schema 4
continuity. Older-schema migration is separate M8.4 host evidence. Physical ARM,
sign-in and publication remain outside scope. Stop before M8.10.
