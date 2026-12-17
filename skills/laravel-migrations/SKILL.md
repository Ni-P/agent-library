---
name: laravel-migrations
description: "Plan and implement Laravel migrations, data backfills and safe schema transitions. Skip read-only Eloquent optimization."
---

# Roll out a Laravel schema change

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Check the database engine and version, existing schema dumps, deployed migration history and overlapping application versions. Add a new migration for deployed schemas.
2. Prefer additive changes. For a required column, add a compatible field, update writers, backfill in resumable key ranges, then enforce constraints once old writers are gone.
3. Check lock duration and engine-specific transactional DDL. Revisit indexes, foreign keys and column modifiers when changing fields. Avoid using evolving application models in historical migrations.
4. Inspect generated SQL where supported. Test only on disposable databases matching production semantics. Document stop conditions and data recovery separately from down().

## Acceptance check

Exercise fresh setup and upgrade with existing rows, including a resumed backfill and an older writer. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/migrations) · Select the version used by this project.
