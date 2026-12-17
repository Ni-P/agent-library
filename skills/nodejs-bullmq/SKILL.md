---
name: nodejs-bullmq
description: "Implement BullMQ processors, retry policies and worker shutdown. Skip general Redis caching."
---

# Make BullMQ retries idempotent

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Map producer, queue name, payload version, worker concurrency and Redis connections. Identify the point where work becomes durable before acknowledgement.
2. Use a durable business key and atomic claim or provider idempotency. Job IDs alone cannot prevent replay after removal. Keep retried stages small and bound backoff and attempts.
3. Separate permanent failures from transient errors. Test duplicate jobs and a failed acknowledgement. Stop accepting work, drain the worker and close owned connections in order.

## Acceptance check

Replay the same logical job after partial completion and verify one business effect and safe shutdown. Record the result and any unverified conditions.

[Documentation](https://docs.bullmq.io/patterns/idempotent-jobs) · Check the version used by this project.
