---
name: vue-performance
description: "Diagnose excessive Vue rerenders, slow lists and bundle growth. Skip server latency."
---

# Profile Vue rendering

1. Measure a representative production interaction. Separate download, parsing, component updates and layout costs.
2. Use stable keys and props. Narrow deep tracking only when update semantics allow it. Consider virtualization for long lists and dynamic imports for optional heavy views.
3. Compare the same trace before and after. Reorder rows and check focus and local edits to catch incorrect identity reuse.

## Acceptance check

Provide update counts or trace evidence and verify row identity. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/best-practices/performance.html) · Match the installed version.
