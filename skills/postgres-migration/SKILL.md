---
name: postgres-migration
description: "Design or validate a PostgreSQL schema migration and rollout plan. Use for table, constraint or backfill changes. Exclude read-only query tuning and live deployment."
---

# Prepare a migration

1. Inspect the deployed database version, existing migration conventions, table size estimates and overlapping client versions. Note unknowns.
2. Identify blocking operations and partial-failure states. For a required new field, consider adding it as nullable, updating writers, backfilling resumably, verifying coverage and enforcing the constraint separately.
3. Check transaction requirements against version-matched documentation. Define a stop condition and a recovery path for each phase. Preserve the source data until recovery has been validated.
4. In a disposable database, test fresh setup, upgrade with existing rows and interruption during backfill. Verify counts, nulls and compatibility with the older writer. If unavailable, provide the checks as unrun.

Deliver migration files when requested and an ordered rollout plan with recovery steps. Leave live databases unchanged.
