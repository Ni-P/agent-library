---
name: nodejs-performance
description: "Diagnose Node latency, CPU bottlenecks or retained memory. Exclude known stream or worker implementation requests."
---

# Measure event-loop and memory pressure

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Choose a repeatable workload and record versions, sizes, concurrency and warmup. Keep instrumentation consistent and distinguish cold starts from steady state.
2. Compare event-loop delay and utilization with CPU and downstream time. Convert monitorEventLoopDelay nanoseconds to the reported units. Check pool saturation before attributing delays to CPU.
3. Separate heap, external buffer memory and resident size. Profile a local representative case. Treat heap snapshots as sensitive and potentially disruptive.
4. Change one bottleneck. Retest small and large inputs and compare output correctness. Report variance and avoid inferring production capacity from one run.

## Acceptance check

Compare matched workloads with latency percentiles, throughput, errors and resource usage. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/perf_hooks.html) · Check the version used by this project.
