---
name: nodejs-redis
description: "Implement Redis cache keys, TTL, invalidation and client lifecycle. Exclude BullMQ job policies."
---

# Manage Node Redis cache state

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Identify the client and version, connection owner and whether Redis stores disposable or authoritative state. Register appropriate error handling before connecting.
2. Include scope and representation version in keys. Use explicit TTL units and atomic value-with-expiry writes. Bound concurrent refills and check a stale read racing with invalidation.
3. Define failure behavior per operation. A best-effort cache may fall back to origin. Authorization and lock failures need explicit handling. Test reconnect limits and close owned clients.

## Acceptance check

Verify miss, hit, expiry, write invalidation and a second tenant. Simulate an unavailable cache. Record the result and any unverified conditions.

[Documentation](https://redis.io/docs/latest/develop/clients/nodejs/) · Check the version used by this project.
