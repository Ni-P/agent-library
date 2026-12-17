---
name: nuxt-state-management
description: "Choose Nuxt useState, page-local values or shared SSR state. Skip Pinia integration."
---

# Scope serialized Nuxt state

1. Map who reads, mutates, owns and resets each value. Decide whether the value can be serialized into public HTML.
2. Use a stable useState key for request-scoped state shared across components. Keep class instances, credentials and connections out of payloads. Avoid shared module-level mutable refs.
3. Verify logout, switching users and independent renders using [state isolation](references/isolation.md). Check the payload size and state after client navigation.

## Acceptance check

No previous account data appears after switching users. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/getting-started/state-management) · Match the installed version.
