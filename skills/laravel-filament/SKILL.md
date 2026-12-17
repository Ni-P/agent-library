---
name: laravel-filament
description: "Change Filament panels, resources, table actions or forms. Skip ordinary Laravel controllers."
---

# Build a Filament resource

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Identify the installed major, panel provider, discovery paths, guard and tenant setup. Follow a sibling resource for schema and action namespaces.
2. Scope the resource query before displaying rows. Check policies and explicit server-side authorization for custom actions. Specify how mixed-permission selections are handled.
3. Validate form state and derive protected fields server-side. Test the correct panel with permitted, forbidden and cross-tenant records, including a direct action call.

## Acceptance check

Verify panel admission, resource visibility and per-record authorization for individual and bulk mutations. Report the evidence and any unverified paths.

[Reference](https://filamentphp.com/docs/5.x/panel-configuration) · Select the version used by this project.
