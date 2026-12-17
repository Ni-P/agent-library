---
name: go-releases
description: "Prepare GoReleaser snapshots, version metadata, archives and checksum verification without publishing."
---

# Verify Go release artifacts

1. Review tags, version injection, target names, archive layout and signing policy. Check configured hooks and destinations before running tooling.
2. Build an isolated snapshot with publishing disabled. Keep platform names unambiguous. Generate checksums and verify signatures using the expected trust source.
3. Extract each archive into a clean directory and run version and help on its native platform. Compare the manifest against the requested matrix.

## Acceptance check

Every artifact maps to the intended commit and no external publication occurs. Report the observed result and remaining gaps.

[Reference](https://goreleaser.com/) · Check the module version and target environment.
