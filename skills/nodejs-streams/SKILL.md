---
name: nodejs-streams
description: "Implement large Node.js file or network transfers with backpressure, cleanup and cancellation. Exclude ordinary promise batches."
---

# Preserve backpressure and cancel pipelines

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Trace source, transforms and destination. Identify object versus byte mode and any operation collecting the full input. A high-water mark is a threshold, not a hard memory cap.
2. Use a promise pipeline when the whole chain shares a lifecycle. In manual writers stop on false and handle drain, close and error. See [transfer pattern](references/pipeline.md).
3. Pass cancellation through the chain. Define who removes partial output and whether an HTTP socket can still send an error response after destruction.
4. Measure peak writableLength separately from process memory. Test split records, empty input and a failing destination. Compare bytes or hashes against a known result.

## Acceptance check

Verify exact output and bounded queued bytes with a slow consumer, then inject failure and abort. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/stream.html) · Check the version used by this project.
