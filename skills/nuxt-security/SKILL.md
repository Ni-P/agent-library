---
name: nuxt-security
description: "Review Nuxt runtime configuration, client payload exposure and server access. Skip authentication provider setup."
---

# Audit Nuxt server boundaries

1. Trace values from runtime config through server handlers, app plugins, page payloads, errors and logs. Identify per-user versus public cache boundaries.
2. Keep secrets in server-only configuration and return minimal public fields. Authorize resources at the server. Avoid forwarding all incoming headers to unrelated origins.
3. Use synthetic markers to inspect HTML, payloads and responses. Send direct anonymous and wrong-account calls and check cache behavior across identities.

## Acceptance check

No private marker appears and unauthorized operations are rejected. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/guide/going-further/runtime-config) · Match the installed version.
