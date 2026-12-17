---
name: go-cross-platform
description: "Separate portable Go behavior from Windows and Linux adapters using file suffixes, build tags and contract tests."
---

# Separate portable Go logic from OS adapters

1. Map filesystem, process, signal and native library assumptions to supported targets. Identify shared behavior and OS-specific guarantees.
2. Keep common code independent of native imports. Select adapters with filename suffixes or explicit constraints. Define unsupported targets clearly.
3. Use [the target matrix](references/targets.md). Inspect selected files and run equivalent contract tests on both operating systems.

## Acceptance check

Both native runs exercise the intended adapter and preserve common semantics. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/go/build) · Check the module version and target environment.
