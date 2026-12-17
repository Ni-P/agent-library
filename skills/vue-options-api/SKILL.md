---
name: vue-options-api
description: "Maintain existing Options API components without an API-style migration."
---

# Maintain Options API components

1. Map data, computed, methods, injected dependencies and mixin collisions. Check instance access through this.
2. Return fresh data per instance. Use regular functions where instance binding is needed. Pair mounted effects with unmount cleanup and preserve existing method callers.
3. Render two instances and change one. Verify computed updates, emitted events and removal of listeners.

## Acceptance check

Each instance retains its own mutable state. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/essentials/reactivity-fundamentals.html) · Match the installed version.
