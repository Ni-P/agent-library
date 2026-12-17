---
name: nodejs-development
description: "Build a Node.js application feature across configuration, business logic and adapters. Exclude isolated package upgrades or framework debugging."
---

# Implement a Node.js feature

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Trace startup from scripts through the entry point to the owning module. Check deployment flags, CLI conventions, supported Node versions and whether tests import this module directly.
2. Follow the existing module format. Parse environment values at the configuration boundary. Distinguish missing, empty and false values. Validate before opening sockets or processing jobs.
3. Separate the operation from startup so tests can supply a temporary adapter. Reuse an existing dependency or compatible built-in API. Keep public options and exit codes stable.
4. Exercise the real entry point with synthetic inputs. Capture stdout separately from diagnostics and verify resources close before normal exit.

## Acceptance check

Exercise valid, missing and malformed inputs. Verify rejected work produces no external effects. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/api/process.html) · Check the version used by this project.
