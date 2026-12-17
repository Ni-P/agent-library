---
name: go-grpc
description: "Change Go protobuf contracts, generated RPC handlers, status codes, streaming and cancellation."
---

# Evolve Go gRPC contracts

1. Inspect proto ownership, generation scripts, existing field numbers and old client behavior.
2. Use additive compatible changes, reserve retired field numbers and regenerate bindings. Propagate deadlines and map errors to stable status codes.
3. Exercise old and new clients, interrupted streams and slow receivers. Check trailers and resource cleanup.

## Acceptance check

Existing clients decode responses and cancelled streams stop producing work. Report the observed result and remaining gaps.

[Reference](https://grpc.io/docs/languages/go/) · Check the module version and target environment.
