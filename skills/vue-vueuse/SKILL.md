---
name: vue-vueuse
description: "Use installed VueUse browser composables and manage resource lifetime. Skip adding a library for trivial logic."
---

# Integrate VueUse utilities

1. Check the exact utility contract, supported platforms and reactive return types for the installed version.
2. Supply an SSR-safe fallback. Respect permission denial and optional browser APIs. Establish which scope owns cleanup and any explicit stop function.
3. Test supported and unsupported clients, unmount and a second instance. Avoid reading browser state during server render.

## Acceptance check

Fallback and cleanup work without browser globals during SSR. Record the evidence and any unverified paths.

[Documentation](https://vueuse.org/guide/) · Match the installed version.
