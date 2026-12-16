---
name: regression-fix
description: "Reproduce and fix a reported software regression with a failing test. Use for changed behavior after an update. Exclude review-only requests and new features."
---

# Fix a regression

1. Establish the last known behavior from a test, specification or user example. Separate the failing input from environmental differences.
2. Minimize the case. Add a test at the lowest layer that still reproduces the user-visible failure. Run it before editing production code and check why it failed.
3. Trace the first incorrect value. Change the responsible branch, then run the same case and an adjacent case that previously worked.
4. If reproduction fails, record the attempted inputs and missing conditions. Mark any speculative change as unverified.

Return the cause, before and after evidence, and remaining uncertainty.
