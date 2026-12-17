---
name: go-web-testing
description: "Test Go handlers, middleware and HTTP clients with httptest recorders and loopback servers."
---

# Test Go handlers and middleware

1. Choose recorder tests for deterministic response behavior and a loopback server for redirects, transport or cancellation.
2. Register the real router and middleware. Use isolated dependencies and explicit principals. Read response results and close bodies.
3. Test missing, denied, successful and interrupted requests. Check headers, persisted effects and cleanup after server close.

## Acceptance check

Tests detect missing middleware and a wrong status code. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/net/http/httptest) · Check the module version and target environment.
