---
name: laravel-octane
description: "Diagnose persistent Laravel Octane worker state and memory issues. Skip ordinary short-lived PHP requests."
---

# Prevent Octane state leakage

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Identify the server and worker lifecycle. Trace application boot, singleton constructors, static collections and callbacks capturing request or tenant state.
2. Resolve current data at execution time or use scoped bindings where appropriate. Clear application-owned mutable context on failure paths too. Avoid keeping request objects in long-lived services.
3. Exercise sequential requests on one isolated worker, including a failed request. Compare memory across repeated batches. Distinguish a lifecycle fix from periodic worker recycling.

## Acceptance check

Run alternating users through one worker and verify isolated state and bounded memory. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/octane) · Select the version used by this project.
