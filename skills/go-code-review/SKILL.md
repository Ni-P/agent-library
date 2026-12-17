---
name: go-code-review
description: "Review a Go patch for introduced correctness, compatibility and concurrency issues without editing."
---

# Review a Go patch without editing

1. Establish the comparison base and changed callers including platform files and generated code owners.
2. Trace error chains, deferred cleanup in loops, copied locks, blocked channel operations and nil interface behavior where relevant.
3. Verify each suspected defect against the declared language version and a concrete call. Rank introduced failures by impact and separate assumptions.

## Acceptance check

Each finding has a location, trigger and test. Files remain unchanged. Report the observed result and remaining gaps.

[Reference](https://go.dev/wiki/CodeReviewComments) · Check the module version and target environment.
