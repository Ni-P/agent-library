---
name: go-background-services
description: "Manage long-running Go workers, readiness, shutdown, retries and durable acknowledgement across supervisors."
---

# Supervise long-running Go work

1. Map startup, readiness, admission, processing and durable acknowledgement. Identify the owner of every worker and resource.
2. Stop accepting work first, drain within a deadline and cancel leftovers. Make retryable operations idempotent and avoid acknowledging incomplete work.
3. Simulate startup failure, stop during a job, repeated stop and restart. Verify cleanup order and pending work recovery.

## Acceptance check

Readiness and worker lifetime agree and unfinished work remains recoverable. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/os/signal) · Check the module version and target environment.
