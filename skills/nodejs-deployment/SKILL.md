---
name: nodejs-deployment
description: "Prepare Node server lifecycle, container readiness and graceful shutdown. Exclude live production rollout."
---

# Drain a Node.js service

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Inspect actual runtime image, entry point, signal forwarding, health probes and termination deadline. Confirm built files and runtime dependencies exist in the final image.
2. Make shutdown idempotent. Withdraw readiness and stop admission before draining requests and jobs. Track upgraded sockets separately. Close shared dependencies only after consumers finish.
3. Reserve a deadline for forced cleanup and diagnostics. Test repeated signals, startup failure and a stalled request in isolation. Document rollback and worker replacement order.

## Acceptance check

Hold a request open during shutdown. Verify new work stops, the request completes and the process exits within budget. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/http.html) · Check the version used by this project.
