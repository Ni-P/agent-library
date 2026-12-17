---
name: nuxt-testing
description: "Create Nuxt runtime, SSR and production browser tests. Skip isolated Vue-only component tests."
---

# Test a Nuxt application

1. Choose the smallest host that preserves the failure. Use a Nuxt runtime for injections and auto-imports and built-server tests for HTML, headers and hydration.
2. Isolate runtime mocks and data keys. Register intercepts before navigation. Keep browser probes distinct from server-side counters and wait for an observable mounted state.
3. Assert raw response and hydrated behavior separately. Exercise a second visit without reloading. Close browsers, server processes and fixtures even on timeout.

## Acceptance check

The test detects a seeded mismatch or duplicate fetch and passes after repair. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/getting-started/testing) · Match the installed version.
