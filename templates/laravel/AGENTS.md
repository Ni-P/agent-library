# Laravel working agreement

## Before changing code

- Read composer.json, composer.lock and the nearest implementation and tests. Identify the PHP and Laravel versions, database driver, frontend stack and test framework. Check CI for the actual runner, including Sail or other containers.
- Match the installed major. Laravel 12 and 13 applications can have different bootstrap layouts after upgrades. Inspect existing registration before adding middleware, providers or routes.
- If Boost is present, consult its project rules and version-matched documentation. Preserve generated guidance. Use the existing toolchain and avoid unrelated dependency changes.

## Implementation

- Use available Artisan generators with --no-interaction and explicit options. Follow the existing namespace and directory layout.
- Keep HTTP concerns in the transport layer. Extract shared behavior when a second caller or a testable business invariant justifies it.
- Validate input, authorize the action against the actual record and derive ownership from trusted context. Preserve tenant boundaries, response fields and existing guards.
- Inspect relationship access during serialization and rendering. Load required data deliberately and measure query growth on collections.
- Keep related writes atomic. Account for transaction rollback, queue retries and duplicate effects. Preserve compatibility with deployed workers during schema changes.

## Verification

- Confirm the effective database is disposable before running database tests. Never reset shared databases or expose credentials.
- Use the existing Pest or PHPUnit suite. Run focused tests first, including denied requests and failure paths. Add a regression test for bug fixes.
- Run the project's configured formatting and static analysis checks for changed code. Review the diff and report observed results, untested paths and any required rollout steps.
