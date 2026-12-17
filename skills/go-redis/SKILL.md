---
name: go-redis
description: "Implement go-redis cache operations, expiry, invalidation and connection recovery."
---

# Maintain Redis integration in Go

1. Inspect client major, topology, owner and whether data is authoritative or disposable.
2. Namespace keys by identity and representation. Use explicit duration units, bounded operations and appropriate atomic updates. Plan invalidation around database commit.
3. Simulate miss, fill, expiry, concurrent writes and an unavailable server. Check identity isolation and client cleanup.

## Acceptance check

Correct data returns after updates and outages have a defined fallback. Report the observed result and remaining gaps.

[Reference](https://redis.io/docs/latest/develop/clients/go/) · Check the module version and target environment.
