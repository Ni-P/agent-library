---
name: go-cli
description: "Implement Go command arguments, standard streams, noninteractive behavior, cancellation and exit codes."
---

# Design a scriptable Go command

1. Record the established flag names, positional arguments, output format, environment defaults and exit codes.
2. Keep parsing and command execution testable with supplied streams. Reserve stdout for requested data and stderr for diagnostics. Exit only after cleanup.
3. Run the built executable with good and bad arguments, empty stdin and redirected output. Compare exact streams and exit codes.

## Acceptance check

Scripts can parse stdout and distinguish usage errors from operation failures. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/flag) · Check the module version and target environment.
