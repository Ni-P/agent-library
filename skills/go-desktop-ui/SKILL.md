---
name: go-desktop-ui
description: "Improve Go desktop focus order, keyboard use, DPI scaling, dialog behavior and accessibility."
---

# Verify Go desktop usability

1. Map focus order, default buttons, shortcuts, accessible labels and modal ownership. Inspect minimum size and display scaling.
2. Use toolkit layouts and theme roles. Keep controls reachable with longer translations and larger text. Restore focus after dismissed dialogs.
3. Test keyboard-only use, high contrast, compact windows and monitor changes on each target. Record screen reader coverage gaps.

## Acceptance check

Users can finish and cancel without a mouse or clipped controls. Report the observed result and remaining gaps.

[Reference](https://docs.fyne.io/explore/layouts/) · Check the module version and target environment.
