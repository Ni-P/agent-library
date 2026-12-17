---
name: go-windows-desktop
description: "Verify Go GUI launch on Windows including WebView2, notifications, screen scaling and non-console errors."
---

# Verify Windows desktop integration

1. Check subsystem, runtime architecture, WebView2 availability when used, DPI awareness and app identity. Reproduce in a standard interactive account.
2. Provide actionable startup diagnostics without relying on a console window. Keep UI updates on the toolkit dispatcher. Handle notification or tray unavailability.
3. Test a packaged launch, missing runtime, monitor scale changes, keyboard interaction and window close during work.

## Acceptance check

The window renders or presents a recovery path and no orphan process remains. Report the observed result and remaining gaps.

[Reference](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/distribution) · Check the module version and target environment.
