---
name: go-desktop-state
description: "Persist and migrate Go desktop preferences and window state across upgrades and monitor changes."
---

# Persist Go application preferences

1. Separate per-window state, durable preferences and credentials. Identify schema versions and concurrent writers.
2. Validate stored values and migrate a copy. Clamp restored window bounds to available displays. Preserve the last good state during failed saves.
3. Exercise first run, malformed preferences, older versions and a disconnected monitor in an isolated profile.

## Acceptance check

Restart restores valid settings and recovery preserves the original data. Report the observed result and remaining gaps.

[Reference](https://docs.fyne.io/explore/preferences/) · Check the module version and target environment.
