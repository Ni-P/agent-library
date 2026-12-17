---
name: nodejs-api
description: "Implement Node.js HTTP routes, pagination, validation or JSON error contracts. Skip framework wiring and unrelated client changes."
---

# Maintain Node.js HTTP contracts

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Trace routing, validation, principal resolution and serialization. Record status, headers, body, null semantics and error codes from an existing consumer.
2. Validate the request before writes. Scope queries before pagination and use a stable unique tie breaker. Cap requested page size and validate cursor structure.
3. Select response fields explicitly. Keep one response owner. Distinguish failures before headers from interrupted bodies and cancel work on a confirmed client disconnect.
4. Test tied sort values across consecutive pages, invalid cursors and a second principal. Compare the old and new wire contract.

## Acceptance check

Check success, empty results, malformed input, denied access and a pre-change client fixture. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/http.html) · Check the version used by this project.
