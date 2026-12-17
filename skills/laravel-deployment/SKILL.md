---
name: laravel-deployment
description: "Prepare a Laravel release checklist and rollback plan for caches, migrations and workers. Exclude executing production deploys."
---

# Plan a Laravel release

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Read the actual deployment pipeline and runtime inventory. Map PHP extensions, assets, writable paths, secret injection and long-running services. Keep secret values out of the report.
2. Order compatible schema expansion, code switch and worker refresh. Check config cache safety, route serialization and existing cache generation steps in a disposable build. Avoid blanket cache clearing.
3. Specify readiness probes, one representative request, a synthetic job and error thresholds. Separate code rollback from database recovery. Delay destructive cleanup until old processes and jobs have drained.

## Acceptance check

Identify the rollback boundary, worker replacement order, health checks and explicit stop conditions. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/deployment) · Select the version used by this project.
