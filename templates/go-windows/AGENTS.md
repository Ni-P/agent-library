# Go on Windows

- Confirm target architecture, Go version, subsystem, manifest, native dependencies and supported Windows versions. Isolate Windows imports in selected source files.
- Choose known folders for the actual user or service identity. Use filepath and handle Unicode, spaces, drive roots, UNC paths and sharing violations. Do not assume the executable directory is writable.
- Close handles before replacement. Exercise a locked destination and preserve recovery data. Review access controls for shared directories and named pipes.
- For services handle SCM control requests and pending states promptly. Test console mode separately. For interactive applications check WebView2 when applicable, DPI changes and startup diagnostics without a console.
- Run native tests, vet and supported race checks on a Windows runner. Launch a packaged build under a standard account and verify settings across upgrades in a disposable environment.
- Record signing and installer verification separately. Keep signing keys outside the repository. A PE header establishes artifact format only.
