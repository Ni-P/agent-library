---
name: vue-security
description: "Protect Vue rendering, user links and untrusted HTML boundaries. Skip server-only policy changes."
---

# Review Vue rendering safety

1. Trace external data to interpolation, raw HTML, URL attributes and dynamically assembled templates. Identify who validates the data.
2. Prefer text rendering and trusted templates. Restrict link schemes and use the established sanitizer for intentionally supported markup. Treat UI permissions as presentation only.
3. Use harmless markup fixtures and unsupported links. Check that displayed text stays inert and denied server operations remain denied.

## Acceptance check

Untrusted markup remains text and links follow the allowed scheme policy. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/best-practices/security.html) · Match the installed version.
