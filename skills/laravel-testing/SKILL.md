---
name: laravel-testing
description: "Write or repair Laravel Pest or PHPUnit tests using factories, framework fakes and database assertions. Skip tests outside Laravel."
---

# Test Laravel behavior

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Inspect tests/Pest.php, phpunit.xml, Tests\TestCase and existing suites. Confirm the effective test database is disposable before using RefreshDatabase. Stop database tests if the target is uncertain.
2. Use a feature test for middleware, policies, persistence or serialization. Reserve plain unit tests for isolated logic. Create minimal factory states and explicitly select the actor and guard.
3. Fake only external boundaries. If Queue::fake verifies dispatch, exercise the job handler separately. Keep the listener under test active. See [parallel examples](references/examples.md).
4. Assert status, returned fields and persisted effects. Include the denied path and verify no write or dispatch. Run the file in isolation and with nearby tests to detect order dependence.

## Acceptance check

Run the selected test and show a real assertion would fail if the expected side effect disappeared. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/database-testing) · Select the version used by this project.
