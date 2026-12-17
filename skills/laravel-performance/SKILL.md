---
name: laravel-performance
description: "Profile a slow Laravel request or job, including cache effectiveness and memory. Skip isolated known relationship bugs."
---

# Measure Laravel latency

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Choose representative synthetic sizes and repeat the same route or job. Record cold and warm timings separately with debug tooling held constant.
2. Separate database, external I/O, serialization and rendering time. Use local instrumentation with redacted input. Follow repeated queries to the call site before changing cache behavior.
3. Select a single measured bottleneck. For caching, include tenant, permissions, locale and filters in keys as needed. Define invalidation on writes and acceptable stale duration.
4. Compare output and resource use across small and large inputs. Test a write followed by a read and a second user. Report sample size and avoid unsupported production claims.

## Acceptance check

Compare the same workload before and after with latency, query count, memory and correctness evidence. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/cache) · Select the version used by this project.
