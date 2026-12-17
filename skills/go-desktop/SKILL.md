---
name: go-desktop
description: "Coordinate Go desktop startup, window lifetime, progress, cancellation and exit across GUI toolkits."
---

# Coordinate a Go desktop lifecycle

1. Trace application startup, window ownership, active tasks and exit conditions. Distinguish closing a window from terminating the app.
2. Keep long operations out of the UI loop. Give each task a cancellation owner and route progress through toolkit dispatch. Drop updates for obsolete windows.
3. Use [the desktop checklist](references/lifecycle.md) for early close, cancellation and repeated opening.

## Acceptance check

Closing during active work does not hang or update a disposed view. Report the observed result and remaining gaps.

[Reference](https://docs.fyne.io/started/apprun/) · Check the module version and target environment.
