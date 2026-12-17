---
name: vue-transitions
description: "Implement Vue enter, leave and list transitions with interruption and reduced motion. Skip unrelated CSS."
---

# Coordinate Vue transitions

1. Determine the actual entering node and stable identity. Choose Transition for one child or TransitionGroup for keyed rows.
2. Keep focus away from outgoing controls. Use explicit completion for JS-only hooks and handle cancellation. Provide a reduced-motion path.
3. Toggle rapidly, reorder and remove items and repeat with motion disabled. Inspect final DOM and focus.

## Acceptance check

No stale nodes or blocked controls after interrupted transitions. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/built-ins/transition.html) · Match the installed version.
