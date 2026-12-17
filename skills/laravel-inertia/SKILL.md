---
name: laravel-inertia
description: "Implement Inertia Laravel responses, shared props, forms and partial reloads. Skip standalone SPA work."
---

# Maintain Inertia page props

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Identify the Laravel adapter and Vue or React client versions. Map shared middleware props, page-specific values and client expectations.
2. Send only authorized fields. Use lazy evaluation for optional expensive props supported by the adapter. Partial reloads require the same page component.
3. Check retained client state after changing filters or accounts. Reset dependent pagination and avoid stale selections. Exercise a failed form submission using the existing redirect and error conventions.

## Acceptance check

Verify initial and partial responses, back navigation and validation errors without exposing private props. Report the evidence and any unverified paths.

[Reference](https://inertiajs.com/partial-reloads) · Select the version used by this project.
