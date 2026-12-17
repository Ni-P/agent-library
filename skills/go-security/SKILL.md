---
name: go-security
description: "Review Go input handling, resource boundaries and dependency exposure. Use for defensive validation and access checks."
---

# Protect Go application boundaries

1. Trace external values to file, command, template and database operations. Identify principal, resource scope and trust transitions.
2. Bound input, validate before effects and use scoped access, structured arguments and parameterized queries. Keep sensitive values out of logs.
3. Exercise allowed and denied fixtures in temporary resources. Review reachable dependency advisories with the project’s security tooling.

## Acceptance check

Invalid or unauthorized input leaves storage unchanged and diagnostics redacted. Report the observed result and remaining gaps.

[Reference](https://go.dev/security/) · Check the module version and target environment.
