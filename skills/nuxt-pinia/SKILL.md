---
name: nuxt-pinia
description: "Integrate Pinia with Nuxt SSR, application context and initial data loading. Skip standalone store design."
---

# Hydrate Pinia in Nuxt

1. Inspect module registration, store discovery and the active application instance. Avoid module-level store initialization before app context exists.
2. Use the request’s Pinia instance. Coordinate initial store actions with the installed callOnce behavior if appropriate. Avoid duplicating the same response in multiple payloads.
3. Compare two simultaneous SSR requests, hydration and a second navigation. Clear identity-dependent state on logout.

## Acceptance check

Initial data is reused and state does not cross requests. Record the evidence and any unverified paths.

[Documentation](https://pinia.vuejs.org/ssr/nuxt.html) · Match the installed version.
