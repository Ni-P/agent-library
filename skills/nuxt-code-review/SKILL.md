---
name: nuxt-code-review
description: "Read-only Nuxt diff review for SSR, caching, routing and authorization regressions. Skip implementing fixes."
---

# Review Nuxt changes

1. Compare the changed files against the merge base. Map each affected path to build, server render, hydration, navigation or event handling.
2. Trace one representative request through middleware, cache policy, handler and serialized payload. Check error status, identity change, client-only assumptions and deployed preset.
3. Report introduced defects with path, line, repeatable sequence and user consequence. Distinguish observed failures from untested deployment assumptions.

## Acceptance check

No edits and each finding names the affected rendering path. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/guide/concepts/rendering) · Match the installed version.
