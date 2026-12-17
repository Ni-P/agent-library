---
name: go-gin
description: "Implement Gin routes, binding, abort behavior and middleware tests in Go."
---

# Implement Gin request flows

1. Inspect engine initialization, middleware order and whether binding methods already write an error response.
2. Choose binding semantics deliberately. Return after aborting when local work must stop. Extract safe values before starting asynchronous work.
3. Exercise the real engine in test mode with invalid, denied and valid payloads. Count writes and service calls.

## Acceptance check

Rejected requests cause one response and zero business mutations. Report the observed result and remaining gaps.

[Reference](https://gin-gonic.com/en/docs/testing/) · Check the module version and target environment.
