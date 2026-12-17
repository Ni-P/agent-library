---
name: nodejs-prisma
description: "Change Prisma Client queries, relations, migrations and transactions in Node. Skip SQL-only administration."
---

# Preserve Prisma transaction boundaries

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Inspect provider, schema location, generated client, migration history and connection lifecycle. Check relation selection and query counts with representative fixtures.
2. Use nested writes for related records or an appropriate transaction for dependent steps. Use its client throughout. Keep remote calls outside interactive transactions and bound retryable conflicts.
3. Review generated SQL before applying it in isolation. Regenerate through existing scripts. Verify uniqueness, partial failure and projection of sensitive fields.

## Acceptance check

Fail the second write and verify rollback. Repeat a concurrent operation against a disposable database. Record the result and any unverified conditions.

[Documentation](https://www.prisma.io/docs/orm/prisma-client/queries/transactions) · Check the version used by this project.
