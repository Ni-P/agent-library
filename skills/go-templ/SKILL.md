---
name: go-templ
description: "Edit templ component source and regenerate type-safe Go HTML renderers. Skip standard html/template files."
---

# Build typed HTML with templ

1. Identify the pinned generator, component inputs, child content and generated file policy.
2. Edit the templ source and pass typed view data. Preserve contextual escaping and render using the request context. Regenerate through existing tooling.
3. Render empty and populated cards with harmless markup as text. Compile consumers and inspect generated diffs.

## Acceptance check

Regeneration is repeatable and unsafe raw rendering is absent. Report the observed result and remaining gaps.

[Reference](https://templ.guide/server-side-rendering/creating-an-http-server-with-templ/) · Check the module version and target environment.
