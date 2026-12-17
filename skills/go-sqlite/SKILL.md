---
name: go-sqlite
description: "Manage local SQLite data in Go desktop applications, including migrations, driver selection, contention and backups."
---

# Operate an embedded Go SQLite store

1. Identify driver, CGO requirements, connection pool behavior, database location and active journal mode. Inspect existing version tracking.
2. Back up through a consistent SQLite mechanism. Keep write transactions short and configure per-connection settings through the selected driver. Plan contention handling.
3. Upgrade a populated disposable copy and test simultaneous reads, contention, interrupted migration and restart. Include companion files in recovery planning.

## Acceptance check

Rows and constraints survive upgrade and a failed upgrade has a verified restore path. Report the observed result and remaining gaps.

[Reference](https://www.sqlite.org/backup.html) · Check the module version and target environment.
