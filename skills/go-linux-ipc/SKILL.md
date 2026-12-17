---
name: go-linux-ipc
description: "Design local Linux Go process communication with Unix domain sockets or D-Bus and explicit peer permissions."
---

# Design local Linux application IPC

1. Choose Unix sockets or D-Bus based on the existing desktop or service boundary. Define which identities may issue each request.
2. Use a private runtime location and verify peer identity as required. Bound message sizes, deadlines and concurrent requests. Check live ownership before stale socket cleanup.
3. Test concurrent starts, malformed messages, peer disconnect and restart using isolated endpoints.

## Acceptance check

Only approved operations run and a second process cannot remove a live endpoint. Report the observed result and remaining gaps.

[Reference](https://man7.org/linux/man-pages/man7/unix.7.html) · Check the module version and target environment.
