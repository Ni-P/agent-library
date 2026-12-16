---
name: safe-refactoring
description: "Restructure existing code while preserving public behavior. Use for extraction, consolidation or module moves. Exclude feature changes and version upgrades."
---

# Safe Refactoring

1. Inventory observable behavior including error types, ordering, side effects and public imports. Compare similar callers for subtle differences before merging branches.
2. Capture representative outputs with characterization tests. Include one boundary where the implementations might diverge. Run against the original code.
3. Move one responsibility at a time. Preserve existing entry points where external callers depend on them. Keep behavior changes separate.
4. Rerun the same checks and inspect the diff for unexpected public changes. Report tested equivalence and any gaps.
