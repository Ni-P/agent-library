---
name: vue-composables
description: "Share reactive Vue logic across consumers. Skip global store design."
---

# Extract a reusable composable

1. Find which values must be independent per call. Specify accepted inputs, returned refs, errors and cancellation ownership.
2. Normalize reactive inputs within the tracked effect. Return named refs when destructuring is expected. Avoid module-scoped mutable state for per-user data.
3. Mount two hosts, update one input, unmount one host and exercise the survivor. Expose a disposer for resources outside component scopes.

## Acceptance check

No observer remains after the last owner unmounts. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/reusability/composables.html) · Match the installed version.
