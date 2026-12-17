---
name: nuxt-nitro
description: "Change Nitro plugins, storage, route rules or runtime presets. Skip single API endpoint logic."
---

# Configure Nitro runtime behavior

1. Identify the installed Nitro version and platform preset. Map runtime hooks, storage drivers and execution lifetimes. Determine which data must survive instance replacement.
2. Keep request state out of shared plugin closures. Use deployment-compatible storage and explicit key namespaces. Restrict shared caching to responses proven public.
3. Test the built output on the intended adapter with cold and warm instances. Verify invalidation, missing bindings and private route exclusions.

## Acceptance check

Data lifetime matches the storage contract and private routes remain isolated. Record the evidence and any unverified paths.

[Documentation](https://nitro.build/) · Match the installed version.
