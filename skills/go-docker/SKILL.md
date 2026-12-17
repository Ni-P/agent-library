---
name: go-docker
description: "Build and test Go container images with correct runtime dependencies, process identity and termination behavior."
---

# Package a Go service in a container

1. Inspect builder and runtime architectures, CGO linkage, embedded assets, certificates and writable paths. Check the actual process entry point.
2. Use a staged build and copy only runtime requirements. Run with a minimally privileged identity and forward termination to the Go process. Keep credentials out of layers.
3. Start locally with representative configuration. Test health, TLS, a read-only filesystem where supported and graceful stop with active work.

## Acceptance check

The final image starts independently and shuts down without losing the held request. Report the observed result and remaining gaps.

[Reference](https://docs.docker.com/build/building/multi-stage/) · Check the module version and target environment.
