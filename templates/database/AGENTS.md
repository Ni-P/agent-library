# PostgreSQL migrations

- Use [migration creation command]. Applied migrations are immutable here. Put corrections in a new migration.
- [local reset command] is for [disposable database identifier] only. Confirm the target before using it.
- Support [oldest deployed client] during rollout. Record when obsolete columns can be removed.
- Validate an empty install and an upgrade from [fixture version] using [commands]. Document recovery for any data transformation.
