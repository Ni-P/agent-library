---
name: go-windows-packaging
description: "Prepare Windows Go MSI or MSIX artifacts and verify signing, upgrades and removal in disposable systems."
---

# Plan MSI or MSIX distribution

1. Identify installer format, scope, architecture, identity, version rules and WebView2 or runtime prerequisites. Confirm the existing signing workflow.
2. Stage only intended files. Keep writable user state outside installation assets. Use approved signing infrastructure and verify signatures without exposing private keys.
3. On disposable Windows test clean install, an older version upgrade, launch, repair where supported and removal. Record unsigned or untested steps.

## Acceptance check

Upgrade retains settings and uninstall removes only owned components. Report the observed result and remaining gaps.

[Reference](https://learn.microsoft.com/en-us/windows/msix/) · Check the module version and target environment.
