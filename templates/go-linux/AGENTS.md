# Go on Linux

- Confirm supported distributions, GOARCH, libc, CGO and shared libraries. Inspect Linux files and active build tags. Use a standard account for ordinary operations.
- Respect XDG config, data, cache, state and runtime paths. Check absolute overrides and secure directory ownership. Distinguish user paths from service directories.
- Avoid inherited shell assumptions. Resolve resources consistently when launched from the desktop, a different directory or a supervisor.
- For systemd match the actual unit Type. Announce readiness after initialization when notify is configured. Handle SIGTERM with a bounded drain inside the service timeout.
- For GUI work check toolkit libraries, display protocol, launcher identity and icons. Test missing optional integrations without breaking launch.
- Run applicable go test, go vet and race checks. Exercise permissions, Unicode paths and termination. Inspect DEB, RPM or AppImage contents before a disposable installation. Report distribution and packaging gaps.
