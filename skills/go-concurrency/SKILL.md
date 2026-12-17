---
name: go-concurrency
description: "Resolve blocked Go channels, goroutine leaks, races and unbounded fan-out. Use when coordinating worker lifetimes."
---

# Coordinate goroutines and channels

1. Draw each sender, receiver and closer. Identify the owner of the last send and every potentially blocking operation.
2. Bound admission and make blocked sends and receives cancellable. Close output only after all producers finish. Avoid holding locks across external calls.
3. Use barriers to exercise early consumer exit and simultaneous completion. Run go test -race where supported and verify workers join.

## Acceptance check

Slow consumers and closed input cannot strand workers. Report the observed result and remaining gaps.

[Reference](https://go.dev/blog/pipelines) · Check the module version and target environment.
