---
name: go-web
description: "Build Go net/http servers, routing and graceful shutdown. Use for server lifecycle and middleware composition."
---

# Build a net/http application

1. Inspect ServeMux patterns, method handling and middleware order. Confirm the declared Go version supports the routing syntax.
2. Configure an explicit server with appropriate header, request and idle budgets. Distinguish streaming endpoints. Pass request contexts downstream.
3. Stop admission, drain with a fresh deadline and wait for Shutdown before exit. Handle upgraded connections separately. See [shutdown](references/shutdown.md).

## Acceptance check

A held request completes while new connections are refused. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/net/http) · Check the module version and target environment.
