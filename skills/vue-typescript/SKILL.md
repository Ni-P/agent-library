---
name: vue-typescript
description: "Type Vue SFC props, emits, template refs and generic component contracts. Skip Node execution issues."
---

# Type a Vue component boundary

1. Read the installed Vue compiler, vue-tsc version and project references. Inspect generated types without editing them.
2. Type event names and payloads, handle nullable template refs and distinguish optional props from defaults. Narrow external data at runtime.
3. Run the repository SFC checker separately from bundling. Exercise a valid consumer and an intentionally invalid fixture outside shipped sources.

## Acceptance check

A wrong payload fails the checker and valid callers compile. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/typescript/composition-api.html) · Match the installed version.
