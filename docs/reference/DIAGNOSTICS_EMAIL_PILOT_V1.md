# Traelyx diagnostics email pilot

## For invited testers

This voluntary pilot helps find recording, GPS and save problems across Android
phones. You can send device and app details, one redacted trip summary, or both.
The pilot uses the private email address in your invitation. Your email address
and anything you include in the message are visible to the maintainers and
handled by the email providers involved. A Traelyx account is optional.

To include a trip, go to **You → Data & Export**, find the drive, and choose
**Export redacted summary**. Save `traelyx-redacted-trip-summary.json`, preview
it, and attach it to your email. It contains trip duration, distance, completion
and other evidence states, event count, and a score when available. The export
omits routes, exact trip times, raw sensor samples, and account and device IDs.
Keep precise `.tripdebug` archives, screenshots, location details, and device
serial numbers out of the email.

Subject `Traelyx pilot report`

```text
I choose to share the details below and the redacted summary I attach, if any,
with the Traelyx maintainers for app diagnostics.

Phone model (optional):
Android version (optional):
Traelyx version and build (optional, under You → Developer / Diagnostics):
What happened (optional):
```

Keep the note short and omit addresses, trip dates, and names. You can stop
participating whenever you like. To ask us to remove a report, reply to its
email thread with `Delete my pilot report`. The pilot aims to delete received
reports and working copies within 30 days. Copies retained by your email
provider or in your Sent folder follow their own deletion controls. The pilot
uses reports for troubleshooting. Model training and public data sharing need
separate consent.

## For maintainers

1. Confirm the dedicated inbox accepts a synthetic test report and that access
   is limited to the maintainer. Use an account with multi-factor authentication
   and disable automatic forwarding. Send the instructions privately to
   invited testers using the actual inbox address.
2. Keep the original thread for deletion requests. Check for the tester's
   affirmative consent and accept device details, up to one redacted JSON
   summary, or both. For attachments, download only the JSON to an ignored local
   directory and run `python -m tool.validate_pilot_summary <attachment.json>`.
   The check validates the attachment format only. It cannot establish consent
   or provenance. Review the message for private details before using it.
3. Remove unexpected attachments or reports containing sensitive details and
   ask the sender for a redacted resubmission. Store only aggregate findings in
   the repository. Keep received messages and working files out of Git,
   public issues, shared storage, and training inputs.
4. Check deletion requests and expiry at least weekly. Delete the pilot thread
   and any downloaded or copied report from maintainer-controlled storage when
   requested or by 30 days from receipt, whichever comes first. Clear the
   corresponding items from Trash where the provider allows it. Keep any
   remaining trouble reports free of sender details and trip records.

Use the [redacted summary format](REDACTED_TRIP_SUMMARY_FORMAT.md) and
[privacy model](../product/PRIVACY_MODEL.md) when reviewing fields. The pilot
reuses the existing Android export, with mail sent by the tester separately.
