---
name: go-windows-service
description: "Handle Go Windows services through the Service Control Manager and x/sys/windows/svc lifecycle events."
---

# Handle Windows service controls

1. Inspect the service identity, configured name, accepted controls, startup budget and termination policy. Keep console debugging separate from service dispatch.
2. Implement the svc.Handler contract. Announce pending states during initialization and shutdown, report running only when ready and keep control handling responsive.
3. Drive status and control channels in tests. Verify stop, shutdown, interrogation and startup failure in a disposable SCM environment when available.

## Acceptance check

Status transitions match actual readiness and repeated stop requests do not duplicate cleanup. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/golang.org/x/sys/windows/svc) · Check the module version and target environment.
