---
name: laravel-code-review
description: "Read-only Laravel diff review for framework-specific correctness and regressions. Skip implementing fixes."
---

# Review a Laravel patch

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Identify the base revision and changed paths. Trace affected routes, listeners, scheduled tasks and consumers. Distinguish introduced problems from pre-existing behavior.
2. Check binding and policy coverage, validated input, tenant filters and serialized fields. Compare valid and denied paths.
3. Inspect relation access during rendering, pagination stability, transaction boundaries, retries, migration compatibility and long-running workers where relevant.
4. Verify suspected defects against framework versions and existing tests. Rank reproducible findings by impact. If none survive, state the remaining coverage gaps.

## Acceptance check

Support each finding with a changed line, triggering input, consequence and focused test. Leave files untouched. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/testing) · Select the version used by this project.
