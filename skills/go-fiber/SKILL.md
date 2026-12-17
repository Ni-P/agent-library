---
name: go-fiber
description: "Implement Fiber routes and verify version-specific context lifetime and asynchronous data ownership in Go."
---

# Maintain Fiber request lifetimes

1. Check the installed major, context lifetime and whether request buffers are reused.
2. Copy values that outlive the handler into owned storage. Follow the version-specific context and cancellation APIs. Avoid retaining pooled contexts.
3. Run successive requests with different bodies and delay background reads until the second completes. Include a malformed body.

## Acceptance check

Delayed consumers retain the correct first payload. Report the observed result and remaining gaps.

[Reference](https://docs.gofiber.io/) · Check the module version and target environment.
