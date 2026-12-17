---
name: laravel-development
description: "Implement a Laravel feature spanning routes, controllers and persistence. Skip isolated query tuning, tests and review-only work."
---

# Build a Laravel feature

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Trace a sibling route through middleware, binding, controller, validation, authorization and response. Check whether bootstrap/app.php or older providers and kernels own the relevant registration.
2. Use the project’s Artisan runner and inspect make commands with --help. Generate only needed files with --no-interaction. Avoid regenerating existing models or installing a new stack.
3. Keep input validation and policy checks at the established boundary. Derive ownership from the authenticated context. Group dependent database writes in a transaction and defer external effects until commit.
4. Preserve redirect versus JSON conventions. Inspect the resulting route list and exercise valid, invalid and unauthorized submissions with a feature test.

## Acceptance check

Verify the allowed request persists the intended state and rejected requests leave it unchanged. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/controllers) · Select the version used by this project.
