---
name: vue-code-review
description: "Read-only Vue patch review for reactivity, rendering and component regressions. Skip implementing fixes."
---

# Review a Vue diff

1. Compare the changed component with real callers. Identify altered props, event timing, slots and assumptions about the Vue minor.
2. Exercise a concrete update sequence including reordered lists, stale requests or remounts. Trace cleanup and keyboard usability.
3. Report only introduced defects with path, line, input sequence and observable effect. Separate missing coverage from verified findings.

## Acceptance check

Each finding has a reproducer and no files change. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/essentials/component-basics.html) · Match the installed version.
