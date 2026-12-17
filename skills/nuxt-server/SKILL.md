---
name: nuxt-server
description: "Write Nuxt server/api or server/routes handlers with H3. Exclude deployment presets."
---

# Implement Nitro request handlers

1. Inspect installed Nitro and H3 versions, route prefix, method suffix and event context. Check real runtime bindings and the existing error contract.
2. Validate route params, query and body. Authenticate the request and authorize the target before reading or writing. Return only required fields and set appropriate status and cache policy.
3. Test with raw HTTP independent of the page. Include invalid data, incorrect method, denied access and a successful request.

## Acceptance check

Allowed calls succeed and rejection leaves no writes or private fields. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/directory-structure/server) · Match the installed version.
