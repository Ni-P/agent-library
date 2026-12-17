---
name: go-config
description: "Resolve Go application settings, per-user paths, precedence, typed validation and safe defaults."
---

# Load Go configuration predictably

1. Document existing precedence for defaults, file, environment and flags. Locate per-user configuration through os.UserConfigDir where appropriate.
2. Track unset versus explicitly empty, zero or false values. Validate before starting services. Keep credentials outside ordinary diagnostics.
3. Test missing, malformed and conflicting inputs with isolated environment and temporary paths. See [configuration path](references/config.md).

## Acceptance check

Explicit overrides survive merging and rejected input cannot partially initialize the app. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/os#UserConfigDir) · Check the module version and target environment.
