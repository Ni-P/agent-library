---
name: nodejs-drizzle
description: "Implement Drizzle ORM schema, transaction or query changes. Skip Prisma and generic SQL reviews."
---

# Validate Drizzle queries and migrations

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Identify dialect, driver, schema source and migration workflow. Confirm transaction support for the actual adapter. Check generated SQL and bound parameter types.
2. Use the transaction handle for every dependent statement. Check affected rows on conditional updates and abort when invariants fail. Avoid interpolating untrusted SQL fragments.
3. Compare migration output with the intended schema. Exercise constraints, empty results and rollback on an isolated instance of the same engine.

## Acceptance check

Verify both balances remain unchanged after injected failure and check the successful transfer on the target dialect. Record the result and any unverified conditions.

[Documentation](https://orm.drizzle.team/docs/transactions) · Check the version used by this project.
