---
name: vue-state-management
description: "Decide between local, provided and shared Vue state. Skip Pinia-specific implementation."
---

# Choose Vue state ownership

1. List readers, writers, lifetime and reset conditions. Separate URL state and server data from transient view choices.
2. Keep local edits near their owner. Lift state to a common parent or use scoped provide/inject before adding a global dependency. Centralize mutations.
3. Test independent roots and account changes. For SSR follow [state isolation](references/isolation.md).

## Acceptance check

A second instance has no accidental state from the first. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/scaling-up/state-management.html) · Match the installed version.
