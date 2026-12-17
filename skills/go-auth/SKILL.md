---
name: go-auth
description: "Enforce Go session validation and resource authorization in web handlers and service operations."
---

# Enforce Go session and object authorization

1. Map credentials to a verified principal, session expiry, tenant and requested object. Check cookie scope and mutation protections.
2. Use established middleware and policy functions. Enforce object access in the server operation. Rotate sessions on privilege changes and redact credentials.
3. Send direct anonymous, expired, wrong-owner and valid requests. Check invalidation after logout and absence of denied writes.

## Acceptance check

A valid identity still cannot access another owner’s resource. Report the observed result and remaining gaps.

[Reference](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · Check the module version and target environment.
