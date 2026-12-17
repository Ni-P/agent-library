---
name: go-interfaces
description: "Design consumer-owned Go interfaces, method sets and test seams when concrete dependencies need substitution."
---

# Design small Go interfaces

1. List methods the actual consumer calls and the concrete types it must accept. Check pointer versus value method sets.
2. Define the smallest useful interface near the consumer. Return concrete types when no abstraction is needed. Document ownership of readers and closers.
3. Compile the real implementation and a minimal fake. Test typed nil behavior where callers rely on nil checks.

## Acceptance check

Both implementations satisfy the consumer without unrelated stub methods. Report the observed result and remaining gaps.

[Reference](https://go.dev/wiki/CodeReviewComments#interfaces) · Check the module version and target environment.
