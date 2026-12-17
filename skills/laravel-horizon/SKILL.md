---
name: laravel-horizon
description: "Investigate Laravel Horizon wait times, supervisor balancing or dashboard access. Skip implementing job handlers."
---

# Diagnose Horizon queues

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Map Redis connections, queue names, active environment and supervisor blocks. Separate backlog growth from slow handlers or external rate limits.
2. Compare arrival rate, runtime distribution, failures and available worker capacity. Check balancing strategy and process limits. Budget connections and memory before increasing concurrency.
3. Check job and supervisor timeouts against retry settings. Test changes with synthetic jobs in isolation. Document graceful process replacement and monitoring without restarting live workers.

## Acceptance check

Compare queue wait and throughput under the same load and verify dashboard access restrictions. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/horizon) · Select the version used by this project.
