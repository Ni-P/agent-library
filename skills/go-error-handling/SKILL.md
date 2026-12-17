---
name: go-error-handling
description: "Diagnose lost Go error identity, wrapping, classification and cleanup failures at application boundaries."
---

# Preserve Go error chains

1. Trace errors to callers using errors.Is or errors.As. Decide which low-level causes are part of the public contract.
2. Add operational context with %w for causes callers may inspect. Map private implementation details at boundaries and avoid repeated logging.
3. Inject open, read and close failures separately. Verify cleanup preserves the primary failure and public errors exclude sensitive data.

## Acceptance check

Wrapped causes remain detectable without string comparisons. Report the observed result and remaining gaps.

[Reference](https://go.dev/blog/go1.13-errors) · Check the module version and target environment.
