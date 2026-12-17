---
name: go-websockets
description: "Implement Go WebSocket session ownership, slow-consumer handling, heartbeats and shutdown."
---

# Manage Go WebSocket connections

1. Check the selected library’s concurrency contract, upgrade policy, identity checks and origin validation.
2. Bound per-peer buffers and message size. Assign read and write ownership and define heartbeat, timeout and overflow policy.
3. Track upgraded sessions outside HTTP shutdown. Simulate a slow reader, revoked access, disconnect and server stop.

## Acceptance check

Healthy peers continue receiving ordered messages and disconnected peers release workers. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/github.com/gorilla/websocket) · Check the module version and target environment.
