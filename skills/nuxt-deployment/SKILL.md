---
name: nuxt-deployment
description: "Plan Nuxt production output for Node, prerendering, serverless or edge. Exclude live publication and platform-specific binding changes."
---

# Prepare a Nuxt deployment

1. Inventory dynamic routes, server endpoints, required secrets, redirects and cache semantics. Identify the actual build command, adapter and output directory.
2. Match rendering to hosting capability. A static artifact needs separate support for dynamic endpoints. Separate build-time values from runtime secrets.
3. Exercise production output locally including a deep link, missing route, asset and protected endpoint. Document rollback and invalidation without a live deployment.

## Acceptance check

All required dynamic behavior has a compatible host and a smoke check. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/getting-started/deployment) · Match the installed version.
