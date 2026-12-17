---
name: laravel-queues
description: "Design Laravel jobs, dispatch timing, retries and idempotent handlers. Exclude Horizon supervisor tuning."
---

# Make queued work safe to retry

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Map the business operation, dispatch transaction, queue backend, retry policy and external effects. Identify the failure window after an effect but before acknowledgement.
2. Use after-commit dispatch when the worker depends on committed rows. Check connection defaults. A rolled-back transaction must not publish work for missing data.
3. Use a durable operation key, a database uniqueness guarantee for local writes and provider idempotency where supported. A unique job lock cannot guarantee exactly-once effects. See [retry scenarios](references/retries.md).
4. Bound network calls and retries. Keep job timeout below the reservation or visibility timeout with margin. Exercise the handler twice and test dispatch separately.

## Acceptance check

Simulate repeat delivery and failure after an external effect. Check rollback and success paths separately. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/queues) · Select the version used by this project.
