---
name: nodejs-code-review
description: "Read-only Node.js diff review for runtime defects, resource leaks and compatibility. Exclude implementation requests."
---

# Review a Node.js patch

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Establish the comparison base and supported runtimes. Trace changed paths through real callers and built entry points. Discard defects already present in the base.
2. Inspect lost awaits, unbounded fan-out, blocking calls, double completion, stream ownership and cleanup after partial startup.
3. Compare validation, authorization, serialized fields, module exports and lockfile changes against the intended contract. Verify framework behavior for the installed major.
4. Prioritize reproducible consequences. Separate uncertain assumptions from findings and report coverage gaps even when the review is clean.

## Acceptance check

Cite a changed line, triggering input, consequence and focused test for each supported defect. Leave files unchanged. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop) · Check the version used by this project.
