---
name: vue-composition-api
description: "Implement Vue setup and lifecycle behavior or convert one Options component. Skip unrelated wholesale rewrites."
---

# Manage setup and lifecycle

1. Map data, derived values, watchers, methods, lifecycle hooks and exposed instance methods. Identify callers using template refs.
2. Register lifecycle hooks synchronously in setup. Keep browser access inside client hooks. Pair every subscription with teardown and account for KeepAlive deactivation.
3. Compare before and after for initial render, activation, updates and remount. Preserve public methods deliberately when using script setup.

## Acceptance check

Repeated mounts leave one active subscription per instance. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/essentials/lifecycle.html) · Match the installed version.
