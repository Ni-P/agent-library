---
name: go-fyne
description: "Build Fyne widgets, layout and background updates with version-appropriate UI dispatch and virtual window tests."
---

# Build responsive Fyne interfaces

1. Check the Fyne version, app lifecycle, widget ownership and build dependencies. Locate existing event callbacks.
2. Run blocking operations separately. For Fyne 2.6+ use fyne.Do for UI updates from background goroutines. Keep callbacks short and cancel work when the view expires.
3. Use the test driver for taps and field changes. Check [native behavior](references/lifecycle.md) separately for focus and scaling.

## Acceptance check

A disabled control ignores input and a valid action updates the intended widget. Report the observed result and remaining gaps.

[Reference](https://docs.fyne.io/started/goroutines/) · Check the module version and target environment.
