---
name: nuxt-cloudflare
description: "Prepare Nuxt for Cloudflare Workers or Pages and verify platform bindings. Skip generic Node hosting."
---

# Run Nuxt on Cloudflare

1. Identify Workers versus Pages, the installed adapter, compatibility date, flags and existing project CLI. Inspect generated entry and assets configuration before choosing a preset.
2. Check dependencies for runtime-specific APIs. Keep secrets in server-side bindings and use isolated local resources. Avoid exposing personalized responses through shared edge caches.
3. Run the project’s local platform preview. Exercise SSR, an asset, a binding-backed endpoint, missing binding and two identities. Record remote-only gaps without deploying.

## Acceptance check

Local preview resolves assets and bindings without leaking user-specific content. Record the evidence and any unverified paths.

[Documentation](https://developers.cloudflare.com/workers/static-assets/migration-guides/vercel-to-workers/nuxt/) · Match the installed version.
