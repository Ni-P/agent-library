---
name: nuxt-migration
description: "Plan and execute Nuxt major upgrades, especially Nuxt 3 to 4. Skip unrelated dependency cleanup."
---

# Upgrade a Nuxt application

1. Record the locked versions, supported runtime, custom directories, layers and module compatibility. Capture a baseline of routes, payloads and build output.
2. Use the target migration guide. Stage directory, data-fetching semantics and generated type changes separately. Review codemod output and preserve explicit path overrides.
3. Regenerate types and compare direct routes, hydration, error pages, module behavior and built output. Document rollback for dependencies and configuration.

## Acceptance check

Baseline routes and consumer contracts still work in the new build. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/getting-started/upgrade) · Match the installed version.
