---
name: nuxt-modules
description: "Author Nuxt Kit modules and build-time integrations. Skip installing an existing UI module."
---

# Build a reusable Nuxt module

1. Inspect the supported Nuxt versions, existing module metadata, options and fixture applications. Identify which code runs at setup and which ships to runtime.
2. Resolve packaged assets relative to the module. Use supported Kit hooks for imports, plugins and components. Keep options typed and defaults overrideable.
3. Load the packed module in a clean fixture. Test default, configured and disabled behavior, generated types and registration counts.

## Acceptance check

The packaged consumer builds without duplicate registration or workspace-only paths. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/api/kit/modules) · Match the installed version.
