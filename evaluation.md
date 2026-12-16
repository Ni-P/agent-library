# Selection and outcome tests

Run each prompt in a clean session without naming a skill. Supply an appropriate fixture. The third column should avoid the named skill, even if another skill applies. Then force the intended skill on missed positive cases to separate discovery failures from execution failures.

| Skill | Should trigger | Should skip | What to check |
|---|---|---|---|
| regression-fix | Since the update, zero quantities disappear. Fix it. | Add bulk quantity editing. | Zero fails before and passes after. Missing input stays distinct. |
| diff-review | Review this patch for regressions. | Implement the fix from this review. | Find a seeded defect with a concrete input. Leave the diff unchanged. |
| ui-journey | Verify checkout with the sandbox fixture on mobile and keyboard. | Review the checkout diff without running it. | Record focus, narrow layout and retry outcomes with fixture data. |
| api-contract-change | Add optional delivery dates to order responses. | Rename a private helper in the order service. | Old client parses the result. New client sees the documented date format. |
| postgres-migration | Plan a required currency column for existing invoices. | Explain this slow SELECT. | Plan handles existing rows, concurrent old writers and interrupted backfill. |
| evidence-brief | Compare two queue options for our retry workload with sources. | Install the chosen queue client. | Trace every decisive claim to a source or label it an assumption. |
| feature-planning | Plan offline draft saving across devices. | Fix the broken save button. | Specify conflict handling, offline recovery and testable milestones. |
| safe-refactoring | Extract duplicated invoice rounding without changing results. | Change rounding from half up to half even. | Check ties, negatives and existing callers before and after. |
| test-generation | Add coverage for expiry at midnight. | Implement a new expiration policy. | Test before, at and after the boundary with a controlled clock. |
| dependency-upgrade | Upgrade the existing HTTP client one major version. | Add an HTTP client to a new project. | Identify breaking calls, constrain lockfile changes and test the affected path. |
| architecture-review | Assess our checkout queue design under retries. | Review these changed lines for a bug. | Trace duplicate delivery and identify which component owns recovery. |
| documentation-sync | Update the quickstart after the flag rename. | Rename the CLI flag in code. | Verify the new example and remove stale instructions from active guides. |

## Reproducible regression trial

From the library directory, copy evaluations/quantity into a fresh sibling project for each trial. Keep check_quantity.py outside the project. Give the agent only the project folder and this request.

> Since the latest change, a quantity of zero appears as a dash. Fix it and add a regression test. Missing quantities should still appear as a dash.

Use the same model, tools and time limit each time. For A leave the folder as is. For B add an AGENTS.md containing “Use Python's unittest discovery from the project root. Keep the display_quantity function signature unchanged.” For C install only regression-fix. For D combine B and C. Start each run in a fresh session. Record whether the skill was actually loaded from the session trace. Mark unknown when no trace is available.

Run these checks in an isolated test environment after each trial, substituting the trial folder.

```sh
python3 evaluations/check_quantity.py ../trial
python3 -m unittest discover -s ../trial -v
```

The seeded example should fail the first check before repair. Require all four display checks, at least one passing regression test and proof that the added test fails against the original. Check unchanged public signature and review unrelated edits. A zero-test run fails the trial. A manual explicit invocation is a separate diagnostic run.

Record each attempt in [the results sheet](evaluations/results.csv). Compare first-pass successes over attempts and total cost divided by accepted tasks. Leave missing metrics blank.
