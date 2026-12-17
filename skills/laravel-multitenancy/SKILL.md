---
name: laravel-multitenancy
description: "Design tenant-aware Laravel queries, jobs, files and caches. Skip single-account authorization changes."
---

# Verify tenant isolation

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Identify shared-schema versus separate database tenancy and any installed tenancy package. Map resolution and membership checks for HTTP, CLI and queue entry points.
2. Enforce tenant scope in queries, route binding, uniqueness rules, storage paths and cache keys. Distinguish explicit central operations from missing context.
3. Restore verified tenant context before processing queued data and clear it after success or failure. Test overlapping record IDs and a removed tenant. Use package-specific interfaces only when installed.

## Acceptance check

Run tenant A, tenant B and an unscoped job in sequence. Check that missing context fails safely. Report the evidence and any unverified paths.

[Reference](https://spatie.be/docs/laravel-multitenancy/v4/basic-usage/making-queues-tenant-aware) · Select the version used by this project.
