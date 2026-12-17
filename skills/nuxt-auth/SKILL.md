---
name: nuxt-auth
description: "Implement Nuxt sign-in, session refresh, protected resources and sign-out. Skip navigation-only redirects."
---

# Maintain Nuxt session flows

1. Trace the installed provider, server validation, cookie attributes, CSRF defenses and the minimal state exposed to clients.
2. Validate protected operations server-side. Scope cookie forwarding to trusted origins. Coordinate concurrent refreshes per session and avoid stale private cache entries.
3. Test fresh login, expiry, logout and a second account using independent contexts. Include direct HTTP access and back navigation.

## Acceptance check

Old session access fails and stale personalized content disappears. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/guide/recipes/sessions-and-authentication) · Match the installed version.
