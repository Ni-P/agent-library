---
name: go-web-performance
description: "Measure Go HTTP throughput and tail latency under representative load. Distinguish handler, pool and upstream costs."
---

# Measure Go HTTP bottlenecks

1. Fix dataset, concurrency, connection reuse and response size. Measure percentiles, errors and throughput separately.
2. Distinguish handler CPU, database wait, upstream latency and slow clients. Use private profiling and representative traffic. Change one bottleneck.
3. Repeat cold and warm runs with identical settings. Verify response equivalence, cache isolation and tail latency.

## Acceptance check

Report measured changes with load conditions and remaining limits. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/net/http/pprof) · Check the module version and target environment.
