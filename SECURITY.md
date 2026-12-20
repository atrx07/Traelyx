# Traelyx — Security Rules and Reporting

## Security posture

Traelyx handles location history, sensor telemetry, account identity, social relationships, and optional user-supplied API keys. Treat compromise or unintended disclosure as high impact even though the project is non-commercial.

## Secrets — never commit

The repository must reject/ignore at minimum:

```text
*.jks
*.keystore
key.properties
.env
.env.*
**/secrets.*
**/*api-key*
```

Do not blindly ignore example configuration files needed for development; use sanitized `.example` files where appropriate.

Never log:

- full access/refresh tokens;
- password material;
- cloud provider API keys;
- release signing passwords;
- unredacted authorization headers.

## Release signing

The release private key is controlled by the maintainer. It must not be generated, uploaded, rotated, or replaced by an agent without explicit maintainer instruction. Initial production signing should happen on a trusted maintainer machine. See `docs/technical/RELEASE_SIGNING.md`.

## Authentication

- Do not implement custom password hashing/authentication if Supabase Auth covers the use case.
- Authorization must be enforced server-side with RLS/policies, not merely by hiding UI.
- Public profile/ranking access must not permit arbitrary private route enumeration.

## Location/privacy

- Precise route data is private by default.
- Leaderboards use derived/sanitized ranking records and must not require public raw trips.
- Guardian access is explicit, permission-scoped, revocable, and audited.
- Cloud commentary must receive sanitized event dossiers by default, not exact coordinates or full raw streams.
- Implicit Android backup and device transfer are disabled by policy v1; precise
  private exports remain user-directed. See `docs/decisions/ADR-0045-explicit-local-data-backup-policy.md`.

## Dependency security

Follow `docs/governance/DEPENDENCY_POLICY.md`. New dependencies need license, maintenance, security, binary-size, and data-flow review.

## Report a vulnerability privately

Use [Report a vulnerability](https://github.com/atrx07/Traelyx/security/advisories/new)
to send a private report to the maintainer through GitHub Security Advisories.
Use the private form for security reports and keep active vulnerabilities out of
public issues and discussions.

Include the affected Traelyx version or commit, Android version if relevant, and
a short description of what happened and what data or functionality is affected.
Share only redacted evidence. Remove precise routes, trip exports, account
details, tokens, API keys, and signing material. The maintainer can follow up in
the private report to coordinate a fix and disclosure.
