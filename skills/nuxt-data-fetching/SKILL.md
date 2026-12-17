---
name: nuxt-data-fetching
description: "Fix Nuxt useFetch, useAsyncData, payload keys or refresh behavior. Skip mutation-only server changes."
---

# Reuse SSR payload data

1. Identify whether the work is an initial read, user mutation or background refresh. Compare server activity with browser requests through hydration.
2. Use SSR-aware reads with stable keys and consistent options. Include relevant route and filter inputs without embedding secrets. Keep side effects outside data loaders.
3. Use [the request checklist](references/fetch.md). Exercise delayed responses, an empty result, retry and identity change. Inspect both HTML and browser requests.

## Acceptance check

One logical initial read and a fresh result after navigation. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/getting-started/data-fetching) · Match the installed version.
