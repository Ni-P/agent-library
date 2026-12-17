---
name: nodejs-hono
description: "Implement Hono routes and middleware on Node.js with the installed adapter. Skip edge-only deployments."
---

# Run Hono on the Node adapter

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Identify the Node adapter, runtime floor and server entry. Keep the application export separate from binding a port. Check any other runtimes importing it.
2. Use request-scoped context for identity. Preserve middleware ordering and await downstream handlers. Keep Node-only APIs within the compatible boundary.
3. Use app.request for route behavior. Exercise streaming, abort and shutdown through an ephemeral local server. Close the listener even after a failing assertion.

## Acceptance check

Compare an app-level request with a real adapter request, including status, headers and body. Record the result and any unverified conditions.

[Documentation](https://hono.dev/docs/getting-started/nodejs) · Check the version used by this project.
