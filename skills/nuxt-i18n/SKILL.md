---
name: nuxt-i18n
description: "Configure Nuxt i18n localized routing, alternate links and locale detection. Skip component-only message formatting."
---

# Verify localized Nuxt routes

1. Inspect locale codes, prefix strategy, translated slugs, fallback and domain mapping. Identify the source of the initial language decision.
2. Use the installed module’s route helpers and locale head integration. Keep language switch destinations tied to the same resource. Avoid conflicting automatic and manual tags.
3. Check direct entry, language switch, cookie behavior and rendered alternate links for each supported locale. Verify unknown routes.

## Acceptance check

Canonical and alternate URLs resolve to the intended locale without loops. Record the evidence and any unverified paths.

[Documentation](https://i18n.nuxtjs.org/docs/guide/seo) · Match the installed version.
