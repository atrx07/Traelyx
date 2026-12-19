# Execution Plan — M8.9 signed upgrade

**Status:** Active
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

- [ ] Verify release version checks, existing signing fixture tests, contracts and source CI.
- [ ] Build and verify the new signed candidate with the pinned identity.
- [ ] Capture pre-upgrade package identity, permissions, local trips, raw export and a nondefault preference.
- [ ] Install in place, confirm higher version and recheck original trip/export and settings.
- [ ] Verify a new recording can save after upgrading, then record limits and publish QA evidence to Git.

No schema or runtime feature change is planned. On-device QA covers schema 4
continuity. Older-schema migration is separate M8.4 host evidence. Physical ARM,
sign-in and publication remain outside scope. Stop before M8.10.
