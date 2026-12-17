---
name: nuxt-development
description: "Implement a Nuxt feature across pages, composables and server handlers. Skip focused hydration debugging."
---

# Build a Nuxt application feature

1. Inspect Nuxt version, srcDir, layers, auto-imports, modules and rendering mode. Check actual app and server locations before generating files.
2. Trace one existing vertical feature. Keep shared code free of server secrets and browser assumptions. Use existing conventions for plugins and route ownership.
3. Regenerate types with project tooling when needed. Build and verify direct entry, a client visit, invalid input and a recoverable failure.

## Acceptance check

Production output serves the intended feature on both entry paths. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/getting-started/introduction) · Match the installed version.
