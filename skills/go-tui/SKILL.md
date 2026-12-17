---
name: go-tui
description: "Build Go Bubble Tea terminal interfaces using asynchronous commands, messages, resizing and terminal restoration."
---

# Build a Bubble Tea terminal interface

1. Confirm the Bubble Tea major and inspect model, messages, commands and view signature. Identify noninteractive fallback behavior.
2. Keep state transitions in Update. Run I/O in commands and tag replies to discard obsolete work. Handle resizing and cancellation explicitly.
3. Feed a deterministic message sequence including narrow widths, delayed replies and quit. Verify terminal restoration in an interactive smoke test.

## Acceptance check

Late messages preserve current selection and exit restores the terminal. Report the observed result and remaining gaps.

[Reference](https://github.com/charmbracelet/bubbletea) · Check the module version and target environment.
