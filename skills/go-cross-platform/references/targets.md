# Target matrix

Inspect go env GOOS GOARCH CGO_ENABLED and go list -json for the owning package under each target. Compare GoFiles, CgoFiles and IgnoredGoFiles. File suffixes such as platform_windows.go select code at compile time.

For a verified pure Go command, these POSIX shell examples build two artifacts. Adjust the main package path and architecture to match the project.

```sh
GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go build -o dist/demo ./cmd/demo
GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build -o dist/demo.exe ./cmd/demo
go version -m dist/demo.exe
```

Record toolchain, tags, architecture, native dependencies, compile outcome, native test outcome and packaged launch for each target. Use target libraries for CGO or a native runner. Check that disabling CGO has not silently removed a required driver. Run race detection on a supported native runner with its required compiler.
