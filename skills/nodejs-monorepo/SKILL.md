---
name: nodejs-monorepo
description: "Change Node workspace dependencies, package boundaries or build order in a monorepo. Skip single-package installs."
---

# Verify workspace boundaries

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Identify the root manager, workspace patterns, task runner and package owning each import. Inspect build graph and supported filter syntax before running scripts.
2. Declare runtime dependencies in the consuming workspace. Check peer requirements and public exports. Resolve cycles through public boundaries rather than sibling source imports.
3. Use the repository manager for lockfile changes. Verify clean builds without stale caches, dependent tests and the consumer path without workspace symlinks.

## Acceptance check

Build the changed workspace and its consumers, then load the packed artifact outside the monorepo. Record the result and any unverified conditions.

[Documentation](https://docs.npmjs.com/cli/v11/using-npm/workspaces) · Check the version used by this project.
