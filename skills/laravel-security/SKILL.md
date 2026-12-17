---
name: laravel-security
description: "Implement or audit Laravel policies, authorization, input trust boundaries and tenant access. Exclude general style review and login setup."
---

# Verify Laravel authorization

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Map each entry point including bulk actions, queued work and Livewire calls. Identify the authenticated actor, guard, tenant and target object. Route binding alone does not grant access.
2. Scope lookups to visible records and enforce the appropriate policy or gate. Check custom policy registration, privileged overrides and existing 403 versus 404 conventions.
3. Validate allowed keys including nested arrays. Derive owner, privilege and tenant fields server-side. Inspect mass assignment and response serialization independently.
4. Use synthetic fixtures for anonymous, permitted and wrong-account requests. Assert denied operations cannot expose private fields or change state.

## Acceptance check

Prove owner access and deny cross-account access with unchanged stored values and no queued work. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/authorization) · Select the version used by this project.
