---
name: go-gorm
description: "Diagnose GORM model updates, hooks, scopes and transaction semantics in Go."
---

# Review GORM persistence semantics

1. Inspect GORM version, soft deletes, hooks, scopes and selected columns. Capture SQL in an isolated environment.
2. Use explicit fields where zero values matter. Keep tenant constraints and transaction handles throughout nested writes. Check error and affected rows.
3. Exercise zero, missing, soft-deleted and wrong-owner records. Trigger a hook failure and verify rollback.

## Acceptance check

The intended row changes once and unrelated rows remain unchanged. Report the observed result and remaining gaps.

[Reference](https://gorm.io/docs/transactions.html) · Check the module version and target environment.
