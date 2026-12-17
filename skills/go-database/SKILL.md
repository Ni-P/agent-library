---
name: go-database
description: "Manage database/sql pools, context-aware queries, transactions, rows and commit errors in Go."
---

# Manage database/sql queries and transactions

1. Trace pool ownership, driver placeholder syntax and transaction boundaries. Inspect database statistics before changing pool limits.
2. Begin with context, defer rollback and execute every dependent operation through the transaction. Close rows and inspect rows.Err. Handle commit errors explicitly.
3. Exercise an empty result, mid-operation failure and cancellation on a disposable database. Check pool recovery.

## Acceptance check

Failed transfers leave both balances unchanged and connections return to the pool. Report the observed result and remaining gaps.

[Reference](https://go.dev/doc/database/execute-transactions) · Check the module version and target environment.
