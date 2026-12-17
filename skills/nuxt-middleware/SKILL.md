---
name: nuxt-middleware
description: "Implement route middleware and redirects. Exclude server request authorization and Nitro middleware."
---

# Control navigation with Nuxt middleware

1. Map named, inline and global middleware order. Determine which checks run on direct entry and again on client navigation.
2. Use destination and source arguments. Return redirects explicitly and guard against self-redirect loops. Avoid duplicate side effects on hydration.
3. Test anonymous, signed-in and expired sessions, direct requests and history. Verify the underlying endpoint enforces access separately.

## Acceptance check

No redirect loop and no accidental public API access. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/directory-structure/app/middleware) · Match the installed version.
