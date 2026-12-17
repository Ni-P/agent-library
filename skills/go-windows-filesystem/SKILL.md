---
name: go-windows-filesystem
description: "Handle Windows known folders, Unicode, UNC paths, AppData and file sharing violations in Go."
---

# Handle Windows paths and sharing

1. Classify local versus roaming data, service account paths and known folders. Inspect drive-relative, UNC and absolute inputs separately.
2. Use filepath operations and handle reserved names, Unicode and case behavior. Close owned handles before replacement. Treat sharing violations separately from permission failures.
3. Test a temporary profile with spaces, a locked destination and a missing parent. Preserve unsaved edits on failure.

## Acceptance check

No data is lost when replacement is blocked and retry succeeds after release. Report the observed result and remaining gaps.

[Reference](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file) · Check the module version and target environment.
