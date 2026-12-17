---
name: go-fuzzing
description: "Build bounded deterministic Go fuzz tests for local parsing and round-trip properties."
---

# Exercise a local Go parser with fuzz tests

1. Choose a deterministic local function and a property such as stable canonical round trips. Seed normal, empty and boundary examples.
2. Keep the target isolated from network and persistent state. Bound expensive inputs and distinguish valid rejections from invariant violations.
3. Run the seed corpus normally, then a time-bounded fuzz session for that target. Minimize any failing sample and rerun it as a regression.

## Acceptance check

Accepted inputs preserve the specified invariant and invalid data returns safely. Report the observed result and remaining gaps.

[Reference](https://go.dev/doc/security/fuzz/) · Check the module version and target environment.
