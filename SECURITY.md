# Security and physical-use boundaries

This is a UID-allowlist demonstration, not a production access-control product. No security certification, physical safety validation or supported-release programme is established here.

## Access and enrolment

Authorisation checks UID membership, not a cryptographic proof of identity or a matching name. The configured master/default UIDs and block key are public source values. Do not treat them as protected credentials or deploy this configuration unchanged.

Master-card enrolment has no second confirmation. There is no application-level user removal or tamper detection. Filesystem access can alter the local allowlist. A corrupt/missing users file falls back to configured users rather than denying all access.

## Persistence and privacy

User writes are not atomic and add_user ignores the save result. Logging can fail while the access flow continues. Names and UIDs are stored without application encryption. The repository ignore rules exclude logs but do not explicitly exclude users.json; review staged files before publishing.

No clock synchronisation, log rotation, retention/deletion process or remote monitoring is supplied. A timestamp is not evidence of an accurate clock.

## Physical safety

Software lock commands do not establish a safe mechanical state. Power loss, actuator faults and emergency egress were not tested. Use a demonstration rig only; obtain an appropriate electrical/mechanical review before any other use. This documentation is not a validated power or wiring design.

## Reporting

Use synthetic identifiers and redact names, real access records and wiring-location details. Use a verified private maintainer channel if available, or request one without publishing sensitive details. No dedicated reporting address, private-reporting feature or response deadline is confirmed by the export.

These are static source observations, not an exhaustive audit or implemented fixes.
