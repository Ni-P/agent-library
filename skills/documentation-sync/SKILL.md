---
name: documentation-sync
description: "Update existing documentation to reflect changed commands, configuration or behavior. Exclude unrelated rewrites and code implementation."
---

# Documentation Sync

1. Identify the authoritative behavior from implementation, tests and current help. Search for old names in prose, examples and generated sources.
2. Update the source of generated pages. Preserve historical changelog entries and clearly label version-specific examples.
3. Exercise safe examples from a clean starting state. For commands with external effects, validate syntax or use a local fixture. Record untested steps.
4. Check links and search again for obsolete instructions. Report updated pages, verified examples and any unresolved discrepancy.
