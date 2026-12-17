---
name: go-sqlc
description: "Change sqlc query definitions, generated Go bindings and transaction-scoped query execution."
---

# Change generated sqlc queries

1. Inspect schema inputs, named query annotations, generated package and selected driver.
2. Edit source SQL and regenerate with the pinned tool. Use transaction-bound queries through WithTx when generated for the adapter. Check null mappings.
3. Compile consumers and exercise no rows, nullable columns and a forced second-write failure on the target engine.

## Acceptance check

Generated output matches source and rollback covers both writes. Report the observed result and remaining gaps.

[Reference](https://docs.sqlc.dev/en/latest/howto/transactions.html) · Check the module version and target environment.
