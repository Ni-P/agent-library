---
name: vue-pinia
description: "Implement Pinia state, getters, actions or store tests outside Nuxt-specific initialization."
---

# Build Pinia stores

1. Identify the installed Pinia instance and setup versus options store. Map state to account and app lifetime.
2. Use storeToRefs for extracted reactive fields. Keep actions callable and define explicit resets for setup stores. Avoid accessing the store before installation.
3. Run actions with fresh Pinia instances. Test rejection, retry, logout and a second app root.

## Acceptance check

No old cart data survives a user switch. Record the evidence and any unverified paths.

[Documentation](https://pinia.vuejs.org/core-concepts/) · Match the installed version.
