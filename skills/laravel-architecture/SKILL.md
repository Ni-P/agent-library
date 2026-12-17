---
name: laravel-architecture
description: "Choose Laravel application boundaries for reusable actions, domain services or DTOs. Skip routine CRUD and patch reviews."
---

# Review Laravel boundaries

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Trace an actual use case from entry points to writes and side effects. Name the rule that must hold regardless of caller.
2. Keep transport concerns in controllers or commands. Extract an action when behavior repeats or requires independent tests. Use a value object when a validated representation prevents invalid states.
3. Prefer concrete injection for straightforward dependencies. Introduce an interface where a real substitution boundary exists. Avoid duplicating Eloquent behind pass-through repositories.
4. Compare the minimal extraction with leaving code in place. Specify transaction ownership, authorization responsibility and dependency lifetimes. Verify each caller independently.

## Acceptance check

Show both entry points retain their contracts and share the same business invariant. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/container) · Select the version used by this project.
