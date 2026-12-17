---
name: vue-vite
description: "Diagnose Vue Vite plugins, aliases, asset paths or environment replacement. Skip Nuxt-managed builds."
---

# Configure a Vue Vite build

1. Compare development and production modes. Inspect plugin order, root, base URL and TypeScript path resolution.
2. Align aliases with the actual bundler and checker. Keep secrets out of client-exposed environment values. Check static versus dynamically resolved asset paths.
3. Build cleanly and serve the output under the intended base. Load a nested route and a lazy chunk.

## Acceptance check

No asset 404s or private environment values in output. Record the evidence and any unverified paths.

[Documentation](https://vite.dev/guide/build) · Match the installed version.
