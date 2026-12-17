---
name: go-development
description: "Implement Go application behavior across an entry point and its owning package. Skip isolated module updates and review-only work."
---

# Implement an idiomatic Go feature

1. Trace the command into its owning package. Read go.mod, workspace files and sibling tests before choosing APIs.
2. Keep parsing and process exit at the edge. Implement the operation with explicit inputs, a useful zero value where practical and errors the caller can act on.
3. Exercise valid, empty and rejected input through the real entry point. Format changed files and run focused tests and vet.

## Acceptance check

Dry runs report intended changes without persistence. Report the observed result and remaining gaps.

[Reference](https://go.dev/doc/effective_go) · Check the module version and target environment.
