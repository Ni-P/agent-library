---
name: api-contract-change
description: "Implement a request or response schema change while preserving client compatibility. Use for endpoint changes. Exclude internal refactors and database-only changes."
---

# Change an API contract

1. Locate the authoritative schema, serializer and one real consumer. Record current behavior for absent, null and malformed input.
2. Compare old and requested payloads. Treat newly required fields, removed enum values and changed error codes as compatibility risks.
3. Choose an additive transition when possible. For an intentional break, follow the project versioning policy and document the client transition.
4. Update schema and implementation together. Regenerate derived artifacts with repository tooling. Run an old-client fixture and a new-client fixture plus one invalid request.

Return a minimal before and after payload, compatibility assessment and check results. Redact personal data.
