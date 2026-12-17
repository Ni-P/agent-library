---
name: laravel-eloquent
description: "Fix Eloquent relationships, N+1 queries, scopes and aggregate loading. Skip schema changes and general latency diagnosis."
---

# Diagnose Eloquent queries

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Measure queries around the entire response, including resource serialization or Blade rendering. Group repeated SQL shapes without logging sensitive bindings.
2. Trace relation methods, owner keys and global scopes. Check [relationship loading](references/relationships.md) before narrowing selected columns.
3. Load required relations in the parent query, aggregate counts in SQL, or use conditional resource fields. Check for relation method calls inside loops that bypass loaded data.
4. Use the [query comparison](references/query-optimization.md) with distinct related records. Include a missing relation and a record excluded by a tenant scope.

## Acceptance check

Compare query counts for one and many records and confirm identical visible data, ordering and access scope. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/eloquent-relationships) · Select the version used by this project.
