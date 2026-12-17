---
name: go-wails
description: "Build Wails desktop applications using Go services, generated frontend bindings, embedded assets and events. Check v2 versus v3 first."
---

# Maintain Wails services and bindings

1. Identify v2 or v3 from go.mod, CLI and frontend imports. Trace service registration, embedded assets and generated bindings. Do not mix major-specific commands.
2. Expose a narrow typed operation. Validate inputs in Go, return safe errors and regenerate client bindings from source. Dispose event subscriptions on window teardown.
3. Run a binding call with valid and missing arguments, then test packaged assets and window close on each target. See [desktop checks](references/lifecycle.md).

## Acceptance check

The frontend contract matches Go and private helpers stay inaccessible. Report the observed result and remaining gaps.

[Reference](https://wails.io/faq/) · Check the module version and target environment.
