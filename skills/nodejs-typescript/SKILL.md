---
name: nodejs-typescript
description: "Resolve Node.js TypeScript runtime, compiler or emitted import issues. Exclude browser-only TypeScript and general style."
---

# Verify TypeScript execution and types

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Identify native stripping, a loader, a bundler or compiler output from scripts. Check the exact Node minor and TypeScript version. Native execution skips type checking and ignores tsconfig transformations.
2. Trace import extensions and aliases through the production loader. Avoid introducing syntax requiring transformation into a strip-only path. Preserve the supported module resolution mode.
3. Narrow unknown input at runtime. Replace unsafe assertions with guards or the existing schema library. Keep type-only imports distinct from values.
4. Run the configured compiler check and a built or native smoke test. Check declaration consumers when exports change. See [runtime checks](references/runtime.md).

## Acceptance check

Run the type check and production entry point separately. Prove an invalid external payload is rejected. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/typescript.html) · Check the version used by this project.
