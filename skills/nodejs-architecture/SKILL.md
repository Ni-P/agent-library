---
name: nodejs-architecture
description: "Design Node.js module boundaries, shared services and resource ownership. Exclude local fixes with no boundary change."
---

# Separate Node.js application lifecycles

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Trace two actual callers. Identify which code owns parsing, authorization, retries, persistence and process lifetime. Locate import-time side effects.
2. Extract the smallest shared operation. Keep transport mapping and signal handling at the entry point. Pass dependencies where lifetime or test substitution matters.
3. Name the owner of every pool, timer, subscription and worker. Keep request state out of shared singletons. Avoid a new abstraction for each wrapper.
4. Test importing the operation without starting a server. Check both entry points on success, failed startup and cancellation.

## Acceptance check

Prove both adapters share the invariant and each owned dependency is closed exactly once. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/modules.html) · Check the version used by this project.
