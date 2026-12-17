---
name: laravel-blade
description: "Implement Blade templates, component slots and escaped output. Skip Livewire state or Inertia pages."
---

# Build accessible Blade components

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Inspect layout inheritance, component discovery and the existing CSS system. Decide which values belong in props, slots and the attribute bag.
2. Use escaped output for user content. Reserve raw HTML for explicit trusted sources. Merge attributes without losing caller classes, IDs or accessibility attributes.
3. Keep database work outside rendering. For forms, preserve CSRF protection, method conventions and error bags. Avoid repopulating secrets. Check rendered HTML for keyboard and screen-reader usability.

## Acceptance check

Render two instances with distinct IDs and verify escaping, labels, old input and error association. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/blade) · Select the version used by this project.
