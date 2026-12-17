---
name: go-linux-desktop
description: "Integrate a Go GUI with Linux application menus, icons, desktop entries, notifications and display sessions."
---

# Integrate with the Linux desktop

1. Check supported desktops, Wayland or X11 constraints, application ID and sandbox portals. Identify where icons and launchers are installed.
2. Match desktop file naming, icon name and executable. Handle field codes as specified and keep notification failures nonfatal.
3. Validate the desktop file and test menu launch with spaces and Unicode in paths. Repeat without notification support in a disposable session.

## Acceptance check

Launching from the menu resolves assets independently of the shell directory. Report the observed result and remaining gaps.

[Reference](https://specifications.freedesktop.org/desktop-entry-spec/latest/) · Check the module version and target environment.
