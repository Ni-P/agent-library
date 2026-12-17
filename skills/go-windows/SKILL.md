---
name: go-windows
description: "Adapt Go applications to Windows process, manifest, native dependency and standard-account requirements."
---

# Integrate Go applications with Windows

1. Inspect architecture, subsystem, manifest, native DLL dependencies and the actual account running the application.
2. Use OS-aware APIs and isolate Windows-specific imports in selected files. Distinguish an interactive session from a service and keep writable data out of protected install paths.
3. Start from Explorer and a terminal with different working directories. Check Unicode arguments, failure reporting and clean process exit.

## Acceptance check

Ordinary users can launch without elevation or inherited shell state. Report the observed result and remaining gaps.

[Reference](https://learn.microsoft.com/en-us/windows/win32/desktop-programming) · Check the module version and target environment.
