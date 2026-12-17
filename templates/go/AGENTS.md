# Go application working agreement

## Before editing

- Locate the owning go.mod, go.sum and any go.work. Check the go and toolchain directives, CI targets, tags, CGO requirements, vendor policy and generated-file headers.
- Trace a caller and a neighboring test. Keep package boundaries small and place implementation details under internal where appropriate. Follow existing layout for small applications.
- Use the repository toolchain. Do not silently upgrade modules, regenerate unrelated files or rely on an uncommitted workspace replacement.

## Implementation

- Prefer a concrete type until a consumer needs a small interface. Keep startup and process exit at the executable boundary so other callers can reuse the same operation.
- Add actionable context to errors. Preserve causes callers need to classify. Check errors from final writes, flushes, commits and closes.
- Propagate context explicitly and release derived timers. Identify who starts and joins each goroutine, closes each channel and owns each shared resource.
- Limit parallel work. Make blocked sends, reads and retries interruptible. Keep external calls outside locks where possible.

## Verification

- Format changed Go files with gofmt. From the owning module run focused tests, go test ./... and go vet ./... as appropriate. Repeat for nested modules affected by the change.
- Run go test -race ./... on supported targets for shared state. Record relevant build tags and toolchain versions.
- Distinguish cross-compilation, native execution and packaged application checks. Report failed and unrun checks and inspect dependency changes before handoff.
