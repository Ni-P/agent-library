# Node.js application guidance

## Find the execution contract

- Inspect the nearest package.json, workspace root, lockfile, Node version files and CI before picking commands. Check production runtime and the lowest supported version. Do not silently switch managers or regenerate a second lockfile.
- Trace the start, build, test, lint and type-check scripts for the owning package. Follow the established JS or TypeScript conventions, module format, framework major and directory layout.
- Keep documented package exports and HTTP responses compatible. Verify emitted artifacts from a consumer when changing entry points. Run type checks separately from native TypeScript execution.

## Implement and operate

- Prefer existing dependencies and built-ins supported across the runtime range. Validate configuration before acquiring resources. Keep startup and signal registration out of reusable modules.
- Await work or give background tasks an explicit error and shutdown owner. Bound concurrency and retry budgets. Propagate deadlines and cancellation through downstream calls.
- Respect writable backpressure. Avoid synchronous I/O and long CPU work on request paths. Measure before introducing workers or caches.
- Validate external data at runtime, check access to the actual object, use parameterized data access and keep secrets out of responses and telemetry.
- Preserve internal error causes and handle each failure once. At shutdown stop admission, drain active work within a deadline, then close dependencies. Release resources on partial startup and cancellation too.

## Verify the change

- Use the existing runner and disposable fixtures. Test success, rejection and relevant timeout or cancellation paths. For bug fixes demonstrate the regression before and after.
- Close timers, sockets, workers and database clients. Investigate tests that require forced exit. Run relevant lint, type, build and consumer checks.
- Review dependency and lockfile changes. Report the versions exercised, commands run and any compatibility gaps.
