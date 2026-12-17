---
name: nodejs-error-handling
description: "Fix Node.js lost rejections, double responses, callback errors and failure recovery. Exclude error message copy edits."
---

# Route asynchronous failures

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Locate the failure channel for each API. Throws, promise rejections, error-first callbacks and emitter error events require different ownership.
2. Await or return work to the owning boundary. Attach emitter handling before starting I/O. Avoid forwarding and rethrowing the same failure into two handlers.
3. Preserve the original cause and classify errors using stable codes. Retry only transient, safe operations within a budget. Keep internal details out of client messages.
4. Exercise early failure, a late failure after output starts and cleanup failure. For fatal process errors use the existing termination and supervision policy.

## Acceptance check

Inject a rejection and verify a single response, one recorded cause and completed cleanup. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/errors.html) · Check the version used by this project.
