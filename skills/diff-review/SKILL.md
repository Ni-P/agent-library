---
name: diff-review
description: "Review a patch or pull request for actionable defects without editing. Use for review requests. Exclude implementation and style-only rewrites."
---

# Review a change

1. Establish the intended behavior and comparison base. Identify changed entry points and trace affected callers.
2. For each suspected defect, construct a concrete input, follow the changed branch and check whether the base already behaved that way.
3. Inspect the nearest test for that case. Use focused checks when available. Discard findings contradicted by caller constraints.
4. Rank by impact. Give the changed file and line, triggering condition, observed consequence and smallest useful test. Separate open questions from findings.

If there are no supported findings, say so and identify any untested paths. Leave files unchanged.
