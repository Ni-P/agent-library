---
name: go-architecture
description: "Share Go domain behavior between HTTP, CLI, GUI and service entry points. Use for package design and import boundaries."
---

# Share Go logic across applications

1. Map the existing dependency graph with go list and identify the first rule repeated across callers.
2. Extract that operation into an importable package. Use internal for private code. Keep startup, UI dispatch and HTTP status mapping in their adapters.
3. Build each command separately and test the shared rule without opening sockets. Check package dependencies for cycles.

## Acceptance check

Both callers expose the same result and preserve their own failure contracts. Report the observed result and remaining gaps.

[Reference](https://go.dev/doc/modules/layout) · Check the module version and target environment.
