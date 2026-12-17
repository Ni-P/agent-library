---
name: nodejs-testing
description: "Write or repair Node.js tests in node:test, Vitest or Jest. Exclude browser-only journeys and production feature work."
---

# Isolate Node.js tests

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Inspect runner configuration, transpilation, mock hoisting and test isolation. Keep existing runner semantics. Reproduce flakes with a recorded order or seed.
2. Control time and randomness at their boundary. Use temporary directories and ephemeral ports. Register cleanup immediately after acquiring resources, even when assertions fail.
3. Await asynchronous assertions and test the public result. Use real local adapters when mocks would obscure serialization or connection cleanup.
4. Check for open handles, shared environment mutations and leaked mock timers. Avoid forced exit flags. Confirm a deliberately incorrect expectation fails in a disposable copy.

## Acceptance check

Run the affected case alone and in the suite. Verify failure detection and natural process exit. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/test.html) · Check the version used by this project.
