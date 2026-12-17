---
name: laravel-livewire
description: "Build or debug Livewire state, actions and rerenders. Skip static Blade-only changes."
---

# Secure Livewire component actions

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Check the Livewire major, component conventions and how mount initializes state. Distinguish initial values from state hydrated on later requests.
2. Treat public properties and action arguments as client input. Resolve records within the current scope and authorize each mutation. Use locked identifiers where supported.
3. Validate before persistence. Use stable keys for dynamic rows. Exercise add, reorder and remove behavior across a second render. Verify errors remain associated with the right field.

## Acceptance check

Test a valid action, invalid data and unauthorized record selection after a state update. Report the evidence and any unverified paths.

[Reference](https://livewire.laravel.com/docs/security) · Select the version used by this project.
