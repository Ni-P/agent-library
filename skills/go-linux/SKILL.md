---
name: go-linux
description: "Adapt a Go application for Linux runtime libraries, unprivileged launch and OS environment assumptions."
---

# Integrate Go applications with Linux

1. Identify supported distributions, architectures, libc, display session and process identity. Inventory runtime libraries and external tools.
2. Separate desktop and service paths. Avoid dependence on the launch directory or a shell profile. Request only permissions required by the operation.
3. Run as an ordinary account with a clean environment and an unrelated working directory. Exercise a missing optional tool and a termination signal.

## Acceptance check

Startup and exit work without global permission changes or hardcoded home paths. Report the observed result and remaining gaps.

[Reference](https://man7.org/linux/man-pages/man7/environ.7.html) · Check the module version and target environment.
