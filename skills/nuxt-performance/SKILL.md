---
name: nuxt-performance
description: "Profile Nuxt SSR latency, payload growth, route caching or hydration overhead. Skip isolated Vue rerender work."
---

# Measure Nuxt delivery costs

1. Measure a production build on representative routes. Separate server time, transferred data, script cost and interaction delay. Compare direct versus client navigation.
2. Inspect serialized fields, duplicated fetches and large eager dependencies. Remove one measured cost at a time. Select prerendering or shared caching only for suitable public data.
3. Repeat cold and warm runs with identical inputs. Compare two users and verify freshness after an update. Report sample size and route-specific trade-offs.

## Acceptance check

Compare payload size and timing while preserving personalized responses. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/guide/concepts/rendering) · Match the installed version.
