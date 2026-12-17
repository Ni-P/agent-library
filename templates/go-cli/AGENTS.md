# Go command-line application

- Inspect existing subcommands, flag aliases, configuration precedence, shell completions, supported targets and example scripts. Preserve public command behavior.
- Keep parsing and execution testable with supplied streams and arguments. Put os.Exit in main after cleanup returns. Use a fresh flag set or command tree for each invocation.
- Keep stdout machine-readable when requested. Route progress and diagnostics to stderr. Respect noninteractive input and avoid prompts or terminal controls in pipelines.
- Validate arguments before writing. Make dry runs side-effect free. Propagate interruption through readers and workers. Restore terminal state on every return path.
- Test help, unknown flags, missing files, empty stdin, spaces, Unicode and cancellation. Check exact stdout, stderr and exit codes using the built executable on each supported operating system.
- Run gofmt, focused tests and vet. Verify archive contents and the extracted command without publishing or signing unless requested.
