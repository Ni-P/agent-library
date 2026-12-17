---
name: go-testing
description: "Write deterministic Go table tests and subtests or diagnose order dependence. Use for general package testing."
---

# Write deterministic Go tests

1. Choose a public behavior and boundary examples from the contract. Check package test conventions and build tags.
2. Use named cases, t.TempDir and cleanup hooks. Avoid parallel tests that mutate process-wide state. Coordinate goroutines with channels instead of sleeps.
3. Run a focused case, then the package with shuffled order and caching disabled. Confirm a seeded defect fails for the intended reason.

## Acceptance check

The edge case fails before correction and repeated runs pass afterward. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/testing) · Check the module version and target environment.
