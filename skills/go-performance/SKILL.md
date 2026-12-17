---
name: go-performance
description: "Benchmark Go CPU, allocations and retained memory with focused profiles. For endpoint latency prefer go-web-performance."
---

# Profile Go allocations and CPU

1. Capture a reproducible workload and a correctness oracle. Record toolchain, architecture, input sizes and concurrency.
2. Benchmark the operation separately from fixture setup. Use benchmem and a representative CPU or allocation profile to find the dominant cost.
3. Compare repeated samples under matched conditions. Check retained buffers, aliasing and output on small and large inputs.

## Acceptance check

Report time and allocations per operation with equivalent output. Report the observed result and remaining gaps.

[Reference](https://go.dev/doc/diagnostics) · Check the module version and target environment.
