---
name: vue-vitest
description: "Fix Vue Vitest runner configuration, mocking and isolation. Skip ordinary component assertion design."
---

# Configure Vitest for Vue

1. Inspect test projects, Vue transform, aliases and DOM environment. Distinguish module import timing from per-test setup.
2. Mock at the right boundary before evaluated imports. Restore spies, fake timers, globals and mounted wrappers. Avoid masking missing browser capabilities.
3. Run the failing file alone and with neighbors in varying order. Check that the selected pattern actually collected tests.

## Acceptance check

The suite passes after reordering without forced process exit. Record the evidence and any unverified paths.

[Documentation](https://vitest.dev/guide/mocking.html) · Match the installed version.
