---
name: vue-inertia
description: "Implement the Vue side of Laravel Inertia page props, visits and forms. Skip standalone Vue Router."
---

# Connect Laravel and Vue through Inertia

1. Check client and server adapters, shared middleware and page prop types. Identify the authoritative validation keys.
2. Use the existing form helper and visit semantics. Preserve appropriate scroll and input state. Limit partial reloads to compatible page components.
3. Exercise a failed submission, successful redirect and browser history. Verify limited props after an account switch with the server-side contract.

## Acceptance check

Validation preserves edits and private props are absent. Record the evidence and any unverified paths.

[Documentation](https://inertiajs.com/forms) · Match the installed version.
