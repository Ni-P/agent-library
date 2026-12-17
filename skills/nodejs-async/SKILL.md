---
name: nodejs-async
description: "Fix Node.js promise fan-out, deadlines, cancellation and partial failures. Exclude stream backpressure and durable queue scheduling."
---

# Bound concurrent asynchronous work

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Define ordering, retry eligibility, failure policy and the total deadline. Inspect connection limits and upstream quotas. A concurrency limit alone does not enforce a rate limit.
2. Pull work from an iterator with a bounded pool. Avoid building all promises up front. Stop admitting work on cancellation and propagate the signal through requests and retry delays.
3. Observe every started promise. Decide whether to drain or abort siblings on error. Preserve the primary failure if cleanup also fails. See [bounded work](references/pool.md).
4. Use controlled gates to force out-of-order completion. Test empty input, an invalid limit, mid-batch rejection and pre-aborted input.

## Acceptance check

Measure peak active work, preserve the result contract and prove cancellation stops new starts. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/globals.html) · Check the version used by this project.
