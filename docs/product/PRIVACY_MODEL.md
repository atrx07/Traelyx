# Traelyx — User Privacy Model

## When to read

Read for any feature that stores, transmits, displays, exports, shares, ranks, or deletes user/trip data.

## 1. Principle

Location history is sensitive. The default is local/private. Cloud and social features are additive and permissioned.

## 2. Local-only mode

Without account:

- trip recording works;
- raw telemetry stays local;
- history works;
- scoring/Drive DNA works;
- replay works;
- procedural commentary works;
- user can delete/export data.

The app should not create a shadow cloud identity merely because the user opened it.

M8.3 policy v1 disables implicit Android cloud backup and device transfer for app
data. Local history is device-bound unless the user explicitly exports it. Export
files are not a promised in-app restore mechanism, and chosen document providers
may sync files independently. This policy cannot remove older OS backup copies.
See [ADR-0045](../decisions/ADR-0045-explicit-local-data-backup-policy.md) for
compatibility and unverified OEM/cross-platform transfer limits.

## 3. Cloud account mode

Account may unlock:

- profile;
- cloud summary sync;
- leaderboards;
- friends/social;
- Guardian Connect;
- online backup if implemented;
- cloud commentary if user separately provides a key.

Account creation must show what begins syncing.

M6.3 starts no trip sync at sign-in. A separate Account review identifies the
private destination and data categories before the user confirms existing
compact summaries. Dates, vehicle labels, precise routes, and raw sensors are
excluded. Future trips require another review. Cancelling the queue does not
remove already uploaded copies; deleting a local trip does not delete its
cloud copy. An upload already in progress may finish. See `SYNC_SPEC.md`.

## 4. Data minimization

### Keep local by default

- precise route;
- raw high-frequency IMU;
- high-frequency GNSS trace;
- detailed replay channel data.

### Suitable for optional cloud summary

- trip ID/user ownership;
- start/end coarse times as needed;
- duration/distance;
- Drive DNA/scoring summaries;
- integrity/rank eligibility;
- aggregate event counts;
- vehicle-class reference;
- social/ranking fields explicitly selected.

Exact final fields are defined in `DATA_MODEL.md` and schemas.

## 5. Public profile separation

Public profile/rank query paths must not grant raw trip access.

A leaderboard should read from a purpose-built sanitized table/view rather than querying private trip geometry.

M6.4 profiles default private. The reviewed publication checkbox and explicit
Save public profile action expose only username/display name to anyone who
knows the exact username. Vehicles remain owner-only. The underlying private
profile/vehicle/trip tables remain inaccessible to anonymous callers.
Unpublishing takes effect when saved successfully; previously copied public
details cannot be recalled. Queued/discarded edits do not imply a changed
cloud visibility. Vehicle copies include only the label and broad class that
the user reviews, leaving original local vehicles and trips untouched.

## 6. Guardian privacy

Guardian permissions are explicit. A safety relationship does not imply route history/live location.

M6.7 separately reviews username/display-name disclosure between driver and
recipient, even for private profiles. Only a hashed short-lived invite is
retained server-side. Acceptance needs final driver confirmation. Location,
speed and trip history remain off and unsupported, and no alert delivery is
available yet. Either participant can disconnect/block; the server retains
bounded participant-only permission audit history. Guardian blocking is separate
from friendship blocking. Codes are transient in-app; explicit copying may
leave a code on the system clipboard until the user clears it.

## 7. AI privacy

BYO cloud commentary sends only the sanitized event dossier required to generate text by default. The app should present a clear "sent / not sent" explanation.

M7.10 defaults to built-in narration with cloud permission off. Keys stay in a
separate secure no-backup namespace; saving/replacing one resets permission.
Each trip separately reviews categorical context and approved wording choices
before a one-use Groq send. No raw sensors, routes, measurements, private IDs or
times are included. Authentication and network metadata reach Groq; account costs
and retention policies apply, and sent requests cannot be recalled. No startup,
background or automatic retry sends. See
[`CLOUD_COMMENTARY_V1.md`](../reference/CLOUD_COMMENTARY_V1.md).

## 8. ML contribution

If users opt in to improve detection:

- obtain explicit consent;
- strip account identity from training artifact where feasible;
- remove/transform precise location unless location is necessary for the specific research question;
- allow contribution to be disabled;
- document retention and dataset versioning;
- do not assume account signup equals training consent.

M7.9 stores post-drive corrections locally, with default-off permission per note.
Editing requires choosing permission again. A separate review/export includes
only categorical detections/reports and source versions, with no IDs, timestamps,
routes, measurements or raw samples. The user chooses a document destination;
Traelyx adds no upload. Revocation/removal stops future app exports but cannot
recall saved files. Receiver consent is an unverified declaration; imports remain
quarantined and blocked from training pending further governance. See
[`EVENT_CORRECTION_V1.md`](../reference/EVENT_CORRECTION_V1.md).

## 9. Deletion

Support:

- delete trip locally;
- delete local raw telemetry while optionally retaining summary where user chooses;
- clear map cache;
- remove cloud commentary credentials;
- disconnect Guardian;
- delete cloud account/data when implemented.

Deletion UX must state what is deleted and what cannot be recovered.

M5.9 deletion is local, user-directed, and confirmation-gated. Retention settings only produce a preview and never trigger background deletion. Raw-only deletion preserves the trip summary, events, and score but can remove route replay and recomputation evidence. Whole-trip deletion has separate consequence copy. Native recorder/finalization guards and exact UUID path checks fail closed before authoritative raw data is removed.

## 10. Export

Exports intended for personal use may contain precise data. Debug/community exports should provide anonymization controls and warn when precise route is included.

M5.9 keeps `.tripdebug` explicitly `precise_private` and not anonymized. Its separate `redacted_trip_summary` version 1 omits precise route, raw telemetry, identifiers, vehicle/account/device identity, storage metadata, and wall-clock time. The app describes it as redacted, not anonymous, and neither export path uploads data.

For the invited [diagnostics email pilot](../reference/DIAGNOSTICS_EMAIL_PILOT_V1.md),
testers separately choose whether to send device details, one redacted summary,
or both to a private maintainer inbox. The email exposes the sender address to
the recipient. Pilot consent covers app troubleshooting. The pilot guide
specifies report expiry and how to request deletion.

## 11. Logging

Production logs should avoid precise coordinates unless a diagnostic mode is explicitly enabled. Diagnostic bundles should allow redaction/anonymization before sharing.

## M6.5 friend requests

A confirmed request shares the sender's saved username/display name with the
recipient, including when the sender's profile is private. Recipients must
accept to become friends. Both names are snapshots from request time, not a
subscription to later private name edits. Relationship lists are participant-
only; no friend graph, email, vehicle, trip, route, score, or Guardian access is
exposed. Block ends the connection and prevents new requests in either
direction; only the blocker sees their block. A separately public profile
remains publicly discoverable. Unblock does not restore friendship. Closed
pairs retain minimal name/state history for abuse/cooldown enforcement, bounded
to 1,000 pairs per account; account/profile deletion cascades relationship rows.

## M6.6 safe comparisons

Local analysis stays on-device. Ranking uses separate per-trip consent to store
a minimized private validation dossier and share only name snapshots, broad
vehicle class and aggregate metrics with current/future accepted friends.
Neither sign-in, friendships, public profiles nor compact-summary sync grants
this consent. No coordinates, exact dates, raw samples, device identifiers,
vehicle labels, speed or physical G values are admitted. Evidence durations,
event categories and bounded severity/confidence weights are sensitive derived
data and are explained in the confirmation. Friend removal/blocking hides the
projection server-side on the next read; UI snapshots require explicit reload.
Withdraw all comparisons deletes this account's ranking evidence across devices;
local trips, original scores, summary sync and friendships remain independent.
