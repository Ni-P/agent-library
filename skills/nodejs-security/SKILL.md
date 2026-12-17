---
name: nodejs-security
description: "Review or implement Node.js input validation, access controls and secret handling. Exclude dependency upgrades and unrelated formatting."
---

# Protect Node.js trust boundaries

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Map transport, parser, identity, authorization and data access. Identify trusted proxies and distinguish verified identity from client-supplied owner or role fields.
2. Bound body size and validate nested keys before expensive work. Resolve records within the authorized scope. Use parameterized operations and allowlist dynamic identifiers.
3. Check response serialization, logs and errors for private fields. Use synthetic secrets when testing redaction. Avoid passing client strings to a shell.
4. Exercise both direct and bulk paths with isolated fixtures. Check for side effects including queued tasks and cached responses.

## Acceptance check

Test permitted, anonymous and wrong-tenant inputs. Confirm denied requests cannot read or mutate protected data. Record the result and any unverified conditions.

[Documentation](https://nodejs.org/en/learn/getting-started/security-best-practices) · Check the version used by this project.
