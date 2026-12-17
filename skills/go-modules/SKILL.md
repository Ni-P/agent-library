---
name: go-modules
description: "Fix go.mod, go.sum, go.work, vendor and replacement issues. Use for dependency or toolchain compatibility."
---

# Maintain Go modules and workspaces

1. Compare go env GOMOD GOWORK, go and toolchain directives, replace entries, vendoring and CI behavior.
2. Identify why the dependency is needed with go mod why. Limit requested version changes and inspect go.mod and go.sum diffs after tidying in the owning module.
3. Test in the workspace and with GOWORK=off where standalone builds are supported. Verify module contents and published import paths.

## Acceptance check

The intended consumer builds without hidden local replacements. Report the observed result and remaining gaps.

[Reference](https://go.dev/ref/mod) · Check the module version and target environment.
