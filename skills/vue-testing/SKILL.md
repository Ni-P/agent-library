---
name: vue-testing
description: "Write Vue component or composable tests. Skip Nuxt runtime integration and runner configuration."
---

# Test Vue component behavior

1. Pick the smallest real host exposing the behavior. Mount with necessary providers and preserve event and slot contracts in stubs.
2. Interact through labels or visible controls. Await Vue updates and settle external promises separately. Control pending operations without arbitrary sleeps.
3. Assert observable DOM and emitted payloads. Unmount and restore timers and mocks even after failure. Prove a seeded change fails.

## Acceptance check

Cover keyboard selection, reset and the disabled path. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/scaling-up/testing.html) · Match the installed version.
