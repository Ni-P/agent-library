---
name: go-linux-packaging
description: "Stage and verify Linux Go application packages including DEB, RPM and AppImage in disposable environments."
---

# Package Linux desktop releases

1. Identify target distribution, architecture and packaging policy. Choose DEB, RPM or AppImage based on the actual distribution channel.
2. Stage binaries, icons, desktop files, metadata and runtime requirements under a temporary root. Verify ABI compatibility and list files before installation.
3. Use a clean disposable environment to install, upgrade, launch and uninstall each selected format. Preserve user-owned data.

## Acceptance check

The application launches without the development tree and upgrades preserve settings. Report the observed result and remaining gaps.

[Reference](https://docs.appimage.org/) · Check the module version and target environment.
