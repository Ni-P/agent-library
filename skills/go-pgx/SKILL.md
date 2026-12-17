---
name: go-pgx
description: "Use pgx PostgreSQL connections, pooling, batches and cancellation in Go."
---

# Manage PostgreSQL access with pgx

1. Identify native pgx versus database/sql adapter, pool limits and statement behavior.
2. Use the correct connection or transaction for dependent operations. Consume or close batch results before reuse and release acquired connections on every path.
3. Test a small pool with concurrent reads, cancellation and a failed statement. Verify recovery with a fresh query.

## Acceptance check

The pool recovers without leaked reservations or idle failed transactions. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/github.com/jackc/pgx/v5) · Check the module version and target environment.
