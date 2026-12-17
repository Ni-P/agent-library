---
name: go-chi
description: "Implement chi subrouters, URL parameters, route groups and scoped middleware in Go."
---

# Compose chi middleware and routes

1. Inspect router mounts, groups and the location of URL parameter extraction.
2. Use the narrowest middleware scope and preserve request context when adding values. Check route matching before assuming parameters are available.
3. Run the mounted router via httptest with sibling public and private paths, unknown IDs and unsupported methods.

## Acceptance check

Protected routes reject anonymous access while public siblings remain reachable. Report the observed result and remaining gaps.

[Reference](https://github.com/go-chi/chi) · Check the module version and target environment.
