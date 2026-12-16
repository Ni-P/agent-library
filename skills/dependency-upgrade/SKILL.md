---
name: dependency-upgrade
description: "Upgrade a named dependency or runtime and verify compatibility. Exclude fresh installations and unrelated code cleanup."
---

# Dependency Upgrade

1. Read the manifest, resolved version, runtime constraints and package manager configuration. Identify direct callers and transitive consumers.
2. Consult release and migration notes for the exact version range. Match breaking changes to actual usage. Capture a baseline test result.
3. Use the existing package manager to update the narrowest requested set. Inspect lockfile churn, peer conflicts and newly introduced installation scripts before executing them.
4. Run affected paths and build checks. Summarize old and new versions, behavior changes, unresolved warnings and the files needed to restore the previous state.
