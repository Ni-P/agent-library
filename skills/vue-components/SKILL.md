---
name: vue-components
description: "Extract Vue components or change props, events, slots and v-model. Skip page fetching."
---

# Design component contracts

1. List callers, documented defaults, fallthrough attributes, slots and events. Check controlled versus locally owned values.
2. Declare inputs and emitted payloads. Request parent updates instead of editing nested props. Preserve slot fallbacks and label forwarding when wrappers change.
3. Mount in a parent and check updates in both directions. Include an omitted optional prop, disabled state and two instances.

## Acceptance check

One user change emits once and the parent can reset the child. Record the evidence and any unverified paths.

[Documentation](https://vuejs.org/guide/components/props.html) · Match the installed version.
