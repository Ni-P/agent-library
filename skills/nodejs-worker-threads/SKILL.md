---
name: nodejs-worker-threads
description: "Design worker_threads pools for measured CPU-bound work. Exclude ordinary network concurrency and durable jobs."
---

# Offload CPU-heavy Node.js work

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Measure CPU time against serialization and transfer cost. Compare an inline baseline with representative sizes. Check runtime CPU limits before sizing the pool.
2. Reuse a bounded pool and cap waiting jobs. Correlate responses by ID, document transfer ownership and avoid transferring shared pooled buffers unintentionally.
3. Handle error and exit without double resolution. Bound replacement attempts and account for cancelled tasks. Drain or reject pending work and await worker termination during shutdown.

## Acceptance check

Compare event-loop responsiveness and output with the original. Test worker failure, overload and process exit. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/worker_threads.html) · Check the version used by this project.
