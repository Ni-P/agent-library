---
name: go-desktop-updates
description: "Plan signed desktop update verification, staging and rollback for Go applications. Exclude live release publication."
---

# Plan verified desktop updates

1. Identify installer ownership, OS, architecture, current channel, signing trust and data compatibility. Respect package-manager ownership.
2. Verify signed release metadata against a trusted key before staging a matched artifact. Reject unexpected downgrades and avoid replacing an active executable in place.
3. Use disposable installations for a bad signature, interrupted download and failed restart. Preserve the last good binary and compatible data.

## Acceptance check

Unverified updates never run and a failed launch can recover. Report the observed result and remaining gaps.

[Reference](https://theupdateframework.io/) · Check the module version and target environment.
