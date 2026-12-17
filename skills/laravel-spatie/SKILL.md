---
name: laravel-spatie
description: "Apply explicitly requested Spatie PHP and Laravel style or review an adopted Spatie ruleset. Skip ordinary PHP edits."
---

# Apply Spatie PHP conventions

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Identify adopted Spatie guidance, repository formatter and static analysis settings. Check for an existing spatie-laravel-php-standards skill before duplicating advice.
2. Limit changes to requested files. Prefer readable guard clauses, explicit types and idiomatic naming where compatible. Treat type changes, named arguments and framework overrides as contract changes.
3. Review formatting separately from behavior. Do not install packages or introduce a project-wide style conversion for a scoped request.

## Acceptance check

Run configured style checks on changed files and confirm public signatures and behavior remain compatible. Report the evidence and any unverified paths.

[Reference](https://github.com/spatie/boost-spatie-guidelines) · Select the version used by this project.
