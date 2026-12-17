# Vue application guidance

## Inspect the application

- Read package.json, the lockfile, workspace configuration and CI. Confirm the Vue compiler and runtime versions, build system, TypeScript settings, rendering mode and test runner.
- Follow the neighboring SFC style. Prefer script setup for new Composition API components where supported. Preserve established Options API contracts during unrelated changes.
- Reuse existing primitives, composables and design tokens. Check parent callers before changing props, events, slots or exposed methods.

## State and rendering

- Let parents own controlled values. Emit updates explicitly. Keep drafts local until submission and avoid mutating nested prop values.
- Derive values with computed. Use watchers for side effects, track precise dependencies and invalidate stale operations before awaiting. Match cleanup APIs to the installed Vue minor.
- Keep shared state scoped to its actual consumers. In SSR, create user-specific mutable state per request. Guard browser APIs and preserve deterministic first markup.
- Use stable keys for reorderable lists. Pair listeners, observers and timers with cleanup including deactivation where needed.

## Verification

- Preserve semantic controls, keyboard navigation, error associations, focus return and reduced motion. Check narrow layouts and long text.
- Test loading, empty, failed and successful states. Include prop changes, out-of-order responses and remounts where relevant.
- Use configured component tests, SFC type checks, lint and production builds. Inspect console warnings and report untested paths.
