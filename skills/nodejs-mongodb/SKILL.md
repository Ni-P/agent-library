---
name: nodejs-mongodb
description: "Change Node MongoDB driver queries, indexes, cursors or sessions. Skip relational ORM workflows."
---

# Scope MongoDB operations

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Inspect driver, deployment topology and document boundaries. Prefer single-document atomic updates where sufficient. Scope filters to the actor and normalize identifier types.
2. Compare query plans with representative documents and compound sort keys. Project required fields and close unfinished cursors. Avoid collecting large result sets into arrays.
3. For multi-document transactions verify topology support, pass the same session and perform operations sequentially. Keep external effects out of retried callbacks. End owned sessions in cleanup.

## Acceptance check

Verify the intended index or transaction outcome with realistic fixtures and check session cleanup after failure. Record the result and any unverified conditions.

[Documentation](https://www.mongodb.com/docs/drivers/node/current/crud/transactions/) · Check the version used by this project.
