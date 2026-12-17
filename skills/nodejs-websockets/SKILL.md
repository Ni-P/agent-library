---
name: nodejs-websockets
description: "Implement WebSocket admission, authorization, flow control or connection cleanup. Skip ordinary HTTP endpoints."
---

# Manage Node WebSocket sessions

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Identify the server library, upgrade path, proxy idle timeouts and identity source. Check origin policy for browser clients and verify authorization on each subscription.
2. Validate incoming message type and size. Bound outgoing buffers per client and choose a documented drop, coalesce or disconnect policy. Avoid blocking healthy clients on one slow peer.
3. Track heartbeat and credential expiry. Release listeners, subscriptions and timers on close or error. Include upgraded sockets in the server shutdown plan.

## Acceptance check

Exercise a slow peer, a denied subscription and disconnect. Verify queues, subscriptions and heartbeat timers are released. Record the result and any unverified conditions.

[Documentation](https://github.com/websockets/ws) · Check the version used by this project.
