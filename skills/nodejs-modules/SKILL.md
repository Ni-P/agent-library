---
name: nodejs-modules
description: "Debug Node package exports, import versus require resolution and built artifacts. Exclude type-only errors."
---

# Resolve ESM and CommonJS entry points

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Find the nearest package.json for each source and emitted file. Inspect type, main, exports, imports and .mjs or .cjs extensions. Trace the consumer’s actual runtime conditions.
2. Inspect packed files and conditional export order. Keep the default fallback last where used. Preserve documented subpaths and avoid exposing internal modules as a convenience fix.
3. Test import and require only where promised. Check default and named export shape, top-level await constraints and duplicate singleton state across loaders.
4. Run consumer tests outside workspace aliases and symlinks. Cover the lowest supported runtime and compare published declaration paths with JS artifacts.

## Acceptance check

Load every advertised entry from a clean consumer and check unsupported internal paths remain private. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/packages.html) · Check the version used by this project.
