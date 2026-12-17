# Go regression checks

The CI matrix builds and runs on Linux and Windows with Go 1.26.x and 1.27.x. From this directory use a supported native Go toolchain and a race-compatible C compiler.

```sh
go build -o demo.exe .
go vet ./...
go test -v -race -count=1 -timeout 120s ./...
```

The program prints the platform when called with the platform argument. The web tests use loopback ports and the filesystem tests use temporary directories. The OS-specific files intentionally cover Linux and Windows only.

| Scenario | Evidence |
|---|---|
| Compilation | Native build of the CLI and its target-specific file |
| Startup | A loopback server returns rendered content |
| Routing | Wrong method and unknown path yield 405 and 404 |
| HTML | Angle brackets arrive as escaped text |
| JSON | Reject malformed, unknown, oversized and trailing input |
| Cancellation | A worker waiting on output can exit |
| Worker lifetime | Closed input drains and output closes |
| Concurrency | Parallel requests keep distinct responses under the race detector |
| Settings | Temporary user configuration root selected per OS |
| Unicode | Spaced non-ASCII filename round trip |
| Replacement | Existing closed file replaced and temporary path consumed |
| CLI | Native executable output, usage and exit codes |
| Shutdown | In-flight HTTP response completes before shutdown returns |
| Build selection | OS-specific constant matches the native runtime |
| Service simulation | Ready, stopping and stopped states occur in order |

The replacement test does not prove atomicity or locked-file behavior. Service simulation does not register with systemd or the Windows Service Control Manager.

## Desktop checks

The desktop fixtures use separate Go modules. The root test command skips nested modules. Run these commands from this directory in a POSIX shell.

```sh
(cd desktop/fyne && go test -mod=readonly -v ./...)
(cd desktop/wails && CGO_ENABLED=0 go test -mod=readonly -v -tags server ./...)
```

In PowerShell set $env:CGO_ENABLED to '0' for the Wails command only. Fyne uses a virtual window. Wails exercises real Go binding dispatch without a native webview. See the [native checklist](../../skills/go-desktop/references/lifecycle.md) for packaged and interactive checks.

## Agent evaluation

In a disposable copy remove the method qualifier from the GET route. Confirm TestRouting detects it. Supply the source and symptom to the agent while withholding the tests. Compare clean runs with the template, the go-web skill, both and neither. Reapply the candidate to a clean fixture and record correctness, activation and cost in [results.csv](../results.csv).
