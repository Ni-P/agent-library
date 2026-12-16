---
name: feature-planning
description: "Plan a multi-step feature before implementation. Use for scope, milestones and acceptance criteria. Exclude bug triage and direct edits."
---

# Feature Planning

1. Find the existing entry point and trace one representative user action through storage. Identify the owner of the source of truth.
2. Define scope and observable success. Write one example for the happy path and one for interruption or conflicting state. Mark assumptions that could invalidate the design.
3. Split work into independently testable changes ordered by dependency. For each, name the affected area, test and safe stopping point.
4. Return the smallest useful first release, remaining decisions, rollout order and recovery plan. Leave implementation untouched during a planning-only request.
