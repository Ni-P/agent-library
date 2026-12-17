---
name: nodejs-package-management
description: "Resolve npm, pnpm or Yarn lockfile drift and reproducible installation failures. Skip framework upgrades and publishing."
---

# Reproduce package installations

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Compare packageManager, manager configuration, CI, lockfile and Node versions. Investigate conflicting evidence before regenerating files. Never expose registry tokens.
2. Check peer ranges, platform-specific packages and lifecycle scripts. Use the original manager and install flags. Inspect integrity and unexpected registry changes.
3. Use a disposable checkout for clean installs. Match npm ci, pnpm frozen mode or the installed Yarn major’s immutable equivalent. Run the affected build and review lockfile churn.

## Acceptance check

Confirm a clean frozen install uses the intended manager and produces no unexpected tracked changes. Record the result and any unverified conditions.

[Documentation](https://docs.npmjs.com/cli/v11/commands/npm-ci) · Check the version used by this project.
