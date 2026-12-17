---
name: go-windows-ipc
description: "Implement local Windows named pipe communication in Go with identity checks and lifecycle handling."
---

# Scope Windows named pipe access

1. Map client and service identities, intended session scope, pipe ownership and allowed operations. Treat the endpoint name as public.
2. Use explicit access controls and server-side authorization. Frame and bound messages and make blocking reads interruptible during service stop.
3. Use isolated pipe names to test permitted clients, rejected identities, truncated messages, disconnect and restart.

## Acceptance check

A rejected client causes no action and blocked operations release on shutdown. Report the observed result and remaining gaps.

[Reference](https://learn.microsoft.com/en-us/windows/win32/ipc/named-pipe-security-and-access-rights) · Check the module version and target environment.
