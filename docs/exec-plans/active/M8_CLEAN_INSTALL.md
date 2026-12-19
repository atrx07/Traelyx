# Execution Plan — M8.8 clean install

**Status:** Complete — signed x86_64 fresh-user path verified offline
**Owner:** agent/maintainer
**Milestone:** M8.8
**Started / last updated:** 2026-12-19

## Context and scope

Authorized after M8.7 closure `7d236b3`. Use the M8.7 pinned APK evidence,
roadmap, release checklist and Android emulator workflow. Verify the fresh user
path on a disposable emulator with the existing x86_64 signed candidate.
Preserve the saved Pixel AVD and physical Tecno, including its new ride.

No source build, new dependencies, schema or runtime changes are planned.
Use local accountless operation, Android prompts and synthetic stationary input.
Do not sign in, access hosted services, copy a real trip or start M8.9.

## Validation

- [x] Match the APK checksum, pinned signer and version; verify package absence before install.
- [x] Verify cold launch, empty history, offline accountless navigation and permission prompts.
- [x] Record a short stationary fixture, check screen-off continuity, save and reopen from History.
- [x] Check persistence across app relaunch, recorder shutdown and app-specific fatal logs.
- [x] Record device/page-size limits and retain sanitized evidence only in Git.
- [x] Synchronize status and roadmap for the completion commit. Verify remote main before reporting.

## Result

Created a new Pixel 10 profile with its own workspace-local AVD data using the
installed API 37 Play Store image. The measured page size was 16 KiB. Disabled
radios and verified no default network. Confirmed the package was absent, then
installed the existing checksum- and pin-verified M8.7 x86_64 APK without replace
or automatic permission flags. Installed bytes matched the original APK.

First launch reached the local Drive screen. Location denial showed setup needed,
and retry granted precise location while using the app. The normal notification
prompt passed. History started empty. A stationary synthetic recording continued
through a 30-second screen-off interval with the foreground recorder active.
End and save returned to idle. The user flow exported an 80-chunk synthetic
archive that passed the pinned inspector, with a maximum motion coverage gap of
29.117 ms for accelerometer and 10 ms for gyroscope. After a cold relaunch, the
completed drive reopened from History with verified evidence and an offline route
view. No app crash or ANR entries were found in the checked buffers.

Shut down the disposable emulator after verification. The saved Pixel AVD and
physical Tecno were untouched. See [aggregate evidence](../../reference/m8-clean-install-v1-result.json).
No source/runtime change or new APK. The [candidate source CI](https://github.com/atrx07/Traelyx/actions/runs/44343328446)
already passed. Stop before M8.9 pending authorization.

## Limits

Fresh emulator evidence does not prove physical ARM compatibility, real sensor
quality, OEM background reliability, an existing signed upgrade or publication readiness.
