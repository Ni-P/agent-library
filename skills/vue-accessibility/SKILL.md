---
name: vue-accessibility
description: "Implement accessible Vue dialogs, navigation, controls and dynamic feedback. Skip style-only edits."
---

# Verify accessible Vue interactions

1. Walk the user journey with keyboard input. Record the active element before and after conditional rendering, teleport or route changes.
2. Prefer native controls. Connect labels and errors with unique stable IDs. Move focus only after rendering and restore it on dismissal.
3. Check tab order, escape, zoom, reduced motion and announced status. Include two component instances and report any untested assistive technology.

## Acceptance check

Focus returns to the trigger and no hidden element is tabbable. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/best-practices/accessibility.html) · Match the installed version.
