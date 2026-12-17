---
name: go-desktop-testing
description: "Verify Go desktop journeys across logic, toolkit tests, native windows and installed builds."
---

# Test Go desktop workflows

1. Separate application behavior, toolkit events, native interactions and installer behavior. Assign each risk to the lowest realistic layer.
2. Inject deterministic storage and controlled tasks. Use toolkit test drivers for input and observable state. Avoid sleeps or real user directories.
3. Follow [the native matrix](references/lifecycle.md). Repeat open, save, cancel and close and check retained subscriptions.

## Acceptance check

Tests detect duplicate actions and clearly identify untested native behavior. Report the observed result and remaining gaps.

[Reference](https://docs.fyne.io/started/testing/) · Check the module version and target environment.
