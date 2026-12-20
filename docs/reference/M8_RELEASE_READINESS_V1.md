# M8.10 release readiness

**Status:** Checks in progress. Distribution held.

## Candidate

The signed candidate is version `0.1.0+2` from
`426cc3c3939325b048c531388bf1683b685d6ec4`. The proposed tag `v0.1.0`
matches the packaged version name and was absent from the remote when checked.
GitHub lists no prior release. The signed predecessor in the upgrade test was
the internal M8.7 build, version `0.1.0+1`. All four
[candidate source CI jobs](https://github.com/atrx07/Traelyx/actions/runs/50512854737)
passed. The [later documentation-only run](https://github.com/atrx07/Traelyx/actions/runs/50641617711)
encountered HTTP 403 fetching the checksum-pinned SQLite asset before validation.
The same failed job was retried with the pin intact.

All three local APKs passed the pinned v2/v3 signature, SHA-256, version, ABI,
alignment and ZIP checks. Their packaged manifest and backup/transfer audits
passed against the approved release policy. The artifact scan found no unknown
matches for the common credential patterns checked. The existing Android
Firebase public client value was recognized from local configuration, with no
values printed. The local reports and release notes draft are under ignored
`.dart_tool/m8-release-readiness/`.

| ABI | Version code | APK bytes | Delta from M8.7 | Bundled model bytes |
|---|---:|---:|---:|---:|
| arm64-v8a | 2002 | 23,364,566 | 0 | 0 |
| armeabi-v7a | 1002 | 20,902,880 | 0 | 0 |
| x86_64 | 4002 | 24,798,151 | 0 | 0 |

## Gate review

| Gate | Disposition |
|---|---|
| Source, formatting, analysis, tests, fixtures and repository contracts | Passed on the exact signed candidate source. Planned tag target matches the build provenance. |
| Release build and signature | Passed for three local APKs. |
| Install, upgrade and locked-screen smoke | Passed for API 37 x86-64 with 16 KiB pages in M8.8 and M8.9. The ARM APKs have package evidence only. |
| Database migration and history | M8.4 host migration/retry rehearsal passed. M8.9 preserved the 80-chunk archive byte for byte and saved a new trip on the current schema. |
| Backup, transfer and permissions | Packaged audit passed for all three candidate APK hashes. OEM execution remains outside the audit. |
| Cloud authorization and payload | No Supabase source changed since the M8.3 audit. M8.5 changed provider failure text and settings feedback. No request contract or live provider acceptance change. |
| Artifact credentials | Common secret-pattern and forbidden filename scan passed on the actual signed candidates. |
| Private reporting | GitHub private vulnerability reporting is enabled and verified through the repository API. The [security policy](../../SECURITY.md) links to the private form. |
| APK and model size | All APK byte sizes match M8.7. No bundled model artifacts. Arm64 is under the provisional size budget. |
| Critical regression and recorder cost | Candidate source suites and signed emulator smoke passed. Physical recorder CPU, delivered sensor rates, and sustained thermal/battery assessment pending. |
| Checksums, notes and known limits | Checksums reverified. Local release notes drafted with device limits and version-1 scoring. Publication stays separate. |

The physical and scientific acceptance gates in the [M7 handoff](M7_HANDOFF_V1.md)
remain open. Unaccepted inference stays disabled. Before publishing, explicitly
resolve the carried M6.8/M7 scope and applicable physical/OEM release limits.
Signed emulator checks do not settle those gates. No release or tag was created.
