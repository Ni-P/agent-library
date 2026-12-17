---
name: nuxt-layers
description: "Extract or debug Nuxt layers, configuration priority and shared overrides. Exclude npm workspace tooling."
---

# Compose Nuxt layers

1. Map extends entries, local layer discovery and effective priority. Identify which application owns each override and dependency.
2. Keep defaults in the shared layer and application-specific values in consumers. Resolve paths from their owning layer and check generated imports for naming collisions.
3. Build two minimal consumers, one overriding a component and one inheriting defaults. Verify routes, styles and configuration separately.

## Acceptance check

One consumer’s override leaves the other unchanged. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/guide/going-further/layers) · Match the installed version.
