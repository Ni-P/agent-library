---
name: vue-reactivity
description: "Fix Vue stale updates, watcher races and dependency tracking. Skip Nuxt payload caching."
---

# Diagnose reactive updates

1. Identify the source of truth. Trace ref access, proxy identity and destructuring. Check installed compiler behavior before assuming destructured props are reactive.
2. Use computed for pure derivations. Watch a precise source for effects. Register cleanup before awaiting and invalidate earlier results even when cancellation is unavailable.
3. Force slow-first and fast-second completion. Check the [async example](references/watch.md) and verify behavior after disposal.

## Acceptance check

Only the latest result commits and unrelated changes do not refetch. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/essentials/watchers.html) · Match the installed version.
