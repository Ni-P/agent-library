---
name: go-linux-filesystem
description: "Resolve Linux XDG configuration, data, state, cache and runtime paths for Go applications."
---

# Place Linux user and runtime files

1. Classify each file as settings, data, state, cache or runtime communication. Determine user versus service ownership.
2. Honor absolute XDG overrides and specification defaults. Check runtime directory ownership and lifetime before creating sockets. Create private directories for sensitive data.
3. Test unset and invalid relative overrides, read-only locations and a fresh user profile. Check deletion of caches leaves user data intact.

## Acceptance check

Each file uses the correct directory and private files have appropriate access. Report the observed result and remaining gaps.

[Reference](https://specifications.freedesktop.org/basedir-spec/latest/) · Check the module version and target environment.
