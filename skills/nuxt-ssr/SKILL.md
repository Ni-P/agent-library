---
name: nuxt-ssr
description: "Diagnose Nuxt SSR discrepancies, browser-only APIs and request leakage. Skip purely client-side styling."
---

# Resolve hydration mismatches

1. Compare raw HTML, parsed DOM and hydrated UI for the same URL. Identify the first differing subtree. Check invalid nesting, locale, time, randomness and browser globals.
2. Use stable server values for first render. Delay browser-only effects until mount and isolate unavoidable client widgets narrowly. Avoid masking warnings by disabling SSR.
3. Follow [state isolation](references/isolation.md). Reproduce with concurrent users and verify meaningful first HTML plus interactive controls after hydration.

## Acceptance check

Concurrent responses are isolated and hydration emits no mismatch. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/guide/best-practices/hydration) · Match the installed version.
