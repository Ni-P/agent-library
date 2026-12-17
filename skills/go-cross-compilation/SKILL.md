---
name: go-cross-compilation
description: "Build Go artifacts for other operating systems and architectures. Verify GOOS, GOARCH, CGO and toolchain constraints."
---

# Build Go artifacts for another target

1. Check go tool dist list, module version, target architecture, tags and native dependencies before selecting a toolchain.
2. Set GOOS and GOARCH per build. Disable CGO only for verified compatible paths. For native dependencies use a target compiler and libraries or a native runner.
3. Follow [the target matrix](references/targets.md). Inspect executable format and embedded build info, then run smoke tests on the target.

## Acceptance check

Report compiled, executed and packaged targets separately with exact flags. Report the observed result and remaining gaps.

[Reference](https://go.dev/cmd/cgo/) · Check the module version and target environment.
