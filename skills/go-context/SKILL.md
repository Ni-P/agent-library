---
name: go-context
description: "Propagate Go context deadlines and cancellation through requests, storage, retries and background tasks."
---

# Propagate Go cancellation and deadlines

1. Trace the incoming context through service calls, HTTP requests, queries and retries. Locate any accidental replacement with a background context.
2. Pass context explicitly as the first argument. Derive timeouts within the parent budget, release timers promptly and reserve values for request-scoped metadata.
3. Use a controlled blocking dependency to test cancellation before admission and during execution. Check cancellation versus deadline errors.

## Acceptance check

The downstream operation returns and its resources are released. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/context) · Check the module version and target environment.
