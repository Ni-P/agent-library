---
name: go-filesystem
description: "Perform portable Go file operations with temporary files, replacement, recovery and handle cleanup."
---

# Implement portable Go file operations

1. Map ownership, path trust, symlink policy and platform guarantees. Use filepath for filesystem names and distinguish lookup failure from missing files.
2. For replacement write a sibling temporary file, check writes and close errors and clean up on failure. Select suitable durability and replacement semantics for each OS.
3. Test spaces, Unicode, existing targets and denied writes. Check open handles on Windows. Do not infer universal atomicity from a successful rename.

## Acceptance check

Failed replacement leaves a recovery path and no abandoned temporary file. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/os#Rename) · Check the module version and target environment.
