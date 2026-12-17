---
name: go-cobra
description: "Extend Cobra command trees in Go, including inherited flags, RunE, help and isolated tests."
---

# Extend Cobra command trees

1. Trace the command tree, persistent flags, local overrides and existing pre-run hooks. Check the installed Cobra version.
2. Build a fresh command per test. Validate arguments before effects and return errors through RunE. Keep usage and error printing under one owner.
3. Exercise help, unknown flags, inherited values and command cancellation with injected streams. Run twice to catch shared flag state.

## Acceptance check

Each invocation reports failures once and sibling commands retain their defaults. Report the observed result and remaining gaps.

[Reference](https://cobra.dev/docs/) · Check the module version and target environment.
