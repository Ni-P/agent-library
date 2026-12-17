# Selection and outcome tests

Run each prompt in a clean session without naming a skill. Supply an appropriate fixture. The third column should avoid the named skill, even if another skill applies. Then force the intended skill on missed positive cases to separate discovery failures from execution failures.

| Skill | Should trigger | Should skip | What to check |
|---|---|---|---|
| regression-fix | Since the update, zero quantities disappear. Fix it. | Add bulk quantity editing. | Zero fails before and passes after. Missing input stays distinct. |
| diff-review | Review this patch for regressions. | Implement the fix from this review. | Find a seeded defect with a concrete input. Leave the diff unchanged. |
| ui-journey | Verify checkout with the sandbox fixture on mobile and keyboard. | Review the checkout diff without running it. | Record focus, narrow layout and retry outcomes with fixture data. |
| api-contract-change | Add optional delivery dates to order responses. | Rename a private helper in the order service. | Old client parses the result. New client sees the documented date format. |
| postgres-migration | Plan a required currency column for existing invoices. | Explain this slow SELECT. | Plan handles existing rows, concurrent old writers and interrupted backfill. |
| evidence-brief | Compare two queue options for our retry workload with sources. | Install the chosen queue client. | Trace every decisive claim to a source or label it an assumption. |
| feature-planning | Plan offline draft saving across devices. | Fix the broken save button. | Specify conflict handling, offline recovery and testable milestones. |
| safe-refactoring | Extract duplicated invoice rounding without changing results. | Change rounding from half up to half even. | Check ties, negatives and existing callers before and after. |
| test-generation | Add coverage for expiry at midnight. | Implement a new expiration policy. | Test before, at and after the boundary with a controlled clock. |
| dependency-upgrade | Upgrade the existing HTTP client one major version. | Add an HTTP client to a new project. | Identify breaking calls, constrain lockfile changes and test the affected path. |
| architecture-review | Assess our checkout queue design under retries. | Review these changed lines for a bug. | Trace duplicate delivery and identify which component owns recovery. |
| documentation-sync | Update the quickstart after the flag rename. | Rename the CLI flag in code. | Verify the new example and remove stale instructions from active guides. |
| laravel-development | Add an authenticated bookmark feature to this Laravel app. | Profile this slow Eloquent query. | Verify the allowed request persists the intended state and rejected requests leave it unchanged. |
| laravel-eloquent | Author queries grow with every post on the Laravel feed. | Add an index in a migration. | Compare query counts for one and many records and confirm identical visible data, ordering and access scope. |
| laravel-testing | Cover a Laravel invoice cancellation with Pest. | Change how the invoice is calculated. | Run the selected test and show a real assertion would fail if the expected side effect disappeared. |
| laravel-security | Restrict Laravel invoice updates to the owning account. | Restyle the invoice page. | Prove owner access and deny cross-account access with unchanged stored values and no queued work. |
| laravel-api | Expose paginated orders through Laravel API Resources. | Build an HTML orders table. | Check item shape, page metadata, authorization and JSON validation failures against client expectations. |
| laravel-migrations | Require a currency field on existing Laravel invoices. | Tune dashboard queries without altering schema. | Exercise fresh setup and upgrade with existing rows, including a resumed backfill and an older writer. |
| laravel-performance | Find why the Laravel dashboard slows down under load. | Rename the dashboard view. | Compare the same workload before and after with latency, query count, memory and correctness evidence. |
| laravel-queues | Prevent duplicate receipts on Laravel job retries. | Tune Horizon dashboard access. | Simulate repeat delivery and failure after an external effect. Check rollback and success paths separately. |
| laravel-architecture | Share checkout behavior between Artisan and HTTP. | Add one validation rule. | Show both entry points retain their contracts and share the same business invariant. |
| laravel-code-review | Review this Laravel PR for framework-specific regressions. | Implement the approved changes. | Support each finding with a changed line, triggering input, consequence and focused test. Leave files untouched. |
| laravel-livewire | Fix Livewire invoice editing after a rerender. | Change a static Blade footer. | Test a valid action, invalid data and unauthorized record selection after a state update. |
| laravel-inertia | Refresh just the Inertia search results after filtering. | Add an unrelated Vue widget. | Verify initial and partial responses, back navigation and validation errors without exposing private props. |
| laravel-filament | Add a scoped bulk archive action in Filament. | Create an Artisan archive command. | Verify panel admission, resource visibility and per-record authorization for individual and bulk mutations. |
| laravel-blade | Extract an accessible Blade form field with error display. | Fix Livewire hydration. | Render two instances with distinct IDs and verify escaping, labels, old input and error association. |
| laravel-sanctum | Fix Sanctum authentication for a first-party SPA. | Update a model policy unrelated to login. | Verify authenticated, anonymous and expired or revoked sessions or tokens through the actual guard. |
| laravel-horizon | Reduce Horizon queue wait for critical mail. | Implement an idempotent email job. | Compare queue wait and throughput under the same load and verify dashboard access restrictions. |
| laravel-octane | Fix locale leaking across Octane requests. | Change a translation string. | Run alternating users through one worker and verify isolated state and bounded memory. |
| laravel-multitenancy | Keep queued exports isolated between Laravel tenants. | Change an avatar within one account. | Run tenant A, tenant B and an unscoped job in sequence. Check that missing context fails safely. |
| laravel-spatie | Align these controllers with our adopted Spatie style. | Fix a Spatie permission lookup bug. | Run configured style checks on changed files and confirm public signatures and behavior remain compatible. |
| laravel-deployment | Plan a Laravel release with schema and worker changes. | Run a production deployment now. | Identify the rollback boundary, worker replacement order, health checks and explicit stop conditions. |
| nodejs-development | Add a configurable dry run to the Node import command. | Upgrade a dependency without changing behavior. | Exercise valid, missing and malformed inputs. Verify rejected work produces no external effects. |
| nodejs-typescript | The Node CLI runs .ts files but CI rejects imports. | Change a CSS module. | Run the type check and production entry point separately. Prove an invalid external payload is rejected. |
| nodejs-async | Limit concurrent requests in a Node batch uploader. | Configure a persistent BullMQ schedule. | Measure peak active work, preserve the result contract and prove cancellation stops new starts. |
| nodejs-testing | Fix a Node test suite that hangs after HTTP tests. | Implement a payment handler. | Run the affected case alone and in the suite. Verify failure detection and natural process exit. |
| nodejs-security | Make tenant-scoped Node exports reject unauthorized requests. | Reformat a route file. | Test permitted, anonymous and wrong-tenant inputs. Confirm denied requests cannot read or mutate protected data. |
| nodejs-api | Add keyset pagination to the Node orders endpoint. | Move an Express router into a separate file. | Check success, empty results, malformed input, denied access and a pre-change client fixture. |
| nodejs-modules | Our package works from source but require fails after packing. | Rename a private function. | Load every advertised entry from a clean consumer and check unsupported internal paths remain private. |
| nodejs-performance | Investigate Node p99 latency under concurrent imports. | Add a health endpoint. | Compare matched workloads with latency percentiles, throughput, errors and resource usage. |
| nodejs-streams | Stop a Node CSV export buffering the entire file. | Limit parallel email sends. | Verify exact output and bounded queued bytes with a slow consumer, then inject failure and abort. |
| nodejs-error-handling | A rejected Node handler bypasses the error boundary. | Rename a log label. | Inject a rejection and verify a single response, one recorded cause and completed cleanup. |
| nodejs-architecture | Share one import operation between a Node CLI and HTTP route. | Fix a single status code. | Prove both adapters share the invariant and each owned dependency is closed exactly once. |
| nodejs-code-review | Review this Node pull request for async regressions. | Apply the review fixes. | Cite a changed line, triggering input, consequence and focused test for each supported defect. Leave files unchanged. |
| nodejs-express | Fix rejected async routes during an Express 5 upgrade. | Write a Fastify plugin. | Exercise one thrown error and one rejected promise through the actual router. Check one response per request. |
| nodejs-fastify | Keep a Fastify authentication hook scoped to admin routes. | Change Express error middleware. | Use injection to prove the protected route and sibling route have the intended hooks and response fields. |
| nodejs-nestjs | Wire an authenticated NestJS endpoint with a scoped provider. | Change a standalone calculation helper. | Resolve the module in a testing container and exercise authorized and denied requests with production-like global pipes. |
| nodejs-hono | Run our Hono router on Node with streaming responses. | Configure an edge worker binding. | Compare an app-level request with a real adapter request, including status, headers and body. |
| nodejs-prisma | Make a Prisma order and inventory write atomic. | Tune a MongoDB driver cursor. | Fail the second write and verify rollback. Repeat a concurrent operation against a disposable database. |
| nodejs-drizzle | Rollback a failed transfer in Drizzle. | Generate Prisma Client. | Verify both balances remain unchanged after injected failure and check the successful transfer on the target dialect. |
| nodejs-mongodb | Keep MongoDB session writes consistent on retry. | Add a PostgreSQL constraint. | Verify the intended index or transaction outcome with realistic fixtures and check session cleanup after failure. |
| nodejs-redis | Stop Redis serving stale prices across tenants. | Adjust BullMQ retry counts. | Verify miss, hit, expiry, write invalidation and a second tenant. Simulate an unavailable cache. |
| nodejs-bullmq | Prevent duplicate invoices after a BullMQ worker restart. | Invalidate Redis profile cache. | Replay the same logical job after partial completion and verify one business effect and safe shutdown. |
| nodejs-observability | Correlate concurrent Node requests with downstream spans. | Change a log message typo. | Trace two interleaved requests and a failure. Confirm no cross-request IDs, secrets or unbounded metric labels. |
| nodejs-deployment | Make this Node service drain requests on SIGTERM. | Publish a deployment to production. | Hold a request open during shutdown. Verify new work stops, the request completes and the process exits within budget. |
| nodejs-monorepo | Fix a workspace package that only runs with hoisted dependencies. | Refresh one standalone lockfile. | Build the changed workspace and its consumers, then load the packed artifact outside the monorepo. |
| nodejs-package-management | Fix a frozen install failure after dependency changes. | Publish the package to npm. | Confirm a clean frozen install uses the intended manager and produces no unexpected tracked changes. |
| nodejs-websockets | Bound outgoing WebSocket buffers for slow clients. | Paginate an HTTP endpoint. | Exercise a slow peer, a denied subscription and disconnect. Verify queues, subscriptions and heartbeat timers are released. |
| nodejs-worker-threads | Move CPU-heavy parsing into a bounded Node worker pool. | Parallelize HTTP calls. | Compare event-loop responsiveness and output with the original. Test worker failure, overload and process exit. |
| vue-development | Add a Vue saved-search panel. | Tune a slow watcher. | Retry restores usable content without duplicate results. |
| vue-components | Extract a controlled Vue quantity field. | Change the checkout API. | One user change emits once and the parent can reset the child. |
| vue-composition-api | Convert this Vue component to script setup. | Keep the existing Options API and fix a typo. | Repeated mounts leave one active subscription per instance. |
| vue-reactivity | An older autocomplete request wins in Vue. | Change the response schema. | Only the latest result commits and unrelated changes do not refetch. |
| vue-composables | Share a Vue resize observer across widgets. | Persist account data globally. | No observer remains after the last owner unmounts. |
| vue-typescript | Type the Vue table selection event. | Set Node loader flags. | A wrong payload fails the checker and valid callers compile. |
| vue-state-management | Share a Vue filter between siblings. | Write a Pinia plugin. | A second instance has no accidental state from the first. |
| vue-forms | Keep Vue form input after a validation failure. | Create database constraints. | One submit sends one payload and errors remain accessible. |
| vue-performance | Profile a slow Vue table selection. | Tune a SQL query. | Provide update counts or trace evidence and verify row identity. |
| vue-testing | Test selection in this Vue dropdown. | Configure Vitest workspace aliases. | Cover keyboard selection, reset and the disabled path. |
| vue-accessibility | Fix focus after closing a Vue dialog. | Update the palette only. | Focus returns to the trigger and no hidden element is tabbable. |
| vue-code-review | Review this Vue component diff. | Apply the component fixes. | Each finding has a reproducer and no files change. |
| vue-pinia | Reset a Pinia cart on logout. | Configure Nuxt SSR store hydration. | No old cart data survives a user switch. |
| vue-router | Vue Router keeps stale user details on ID change. | Add Nuxt page middleware. | Both history and param changes show the correct record. |
| vue-vueuse | Use VueUse to observe element visibility. | Write a server-only cache. | Fallback and cleanup work without browser globals during SSR. |
| vue-vite | Fix broken assets under a Vite subpath. | Change a Nitro preset. | No asset 404s or private environment values in output. |
| vue-vitest | Fix order-dependent Vue Vitest mocks. | Design an accessible dropdown. | The suite passes after reordering without forced process exit. |
| vue-i18n | Localize Vue basket counts. | Generate Nuxt alternate URLs. | Counts update in both languages and fallback is intentional. |
| vue-options-api | Fix shared state in an Options API component. | Convert this component to script setup. | Each instance retains its own mutable state. |
| vue-transitions | Animate a Vue list reorder. | Change route authorization. | No stale nodes or blocked controls after interrupted transitions. |
| vue-inertia | Map Laravel errors to an Inertia Vue form. | Add a Nuxt server endpoint. | Validation preserves edits and private props are absent. |
| vue-security | Render user-authored descriptions safely in Vue. | Optimize a watcher. | Untrusted markup remains text and links follow the allowed scheme policy. |
| nuxt-development | Build a Nuxt product details feature. | Fix one standalone Vue watcher. | Production output serves the intended feature on both entry paths. |
| nuxt-routing | Add a nested Nuxt project route. | Configure a Vite alias. | Correct layout, resource and 404 semantics on direct and client entry. |
| nuxt-data-fetching | Nuxt loads the catalog twice on first visit. | Refactor a POST handler only. | One logical initial read and a fresh result after navigation. |
| nuxt-ssr | Nuxt shows another visitor's name in SSR. | Change a client-only icon. | Concurrent responses are isolated and hydration emits no mismatch. |
| nuxt-server | Create a Nuxt server endpoint for invoices. | Tune worker deployment configuration. | Allowed calls succeed and rejection leaves no writes or private fields. |
| nuxt-state-management | Share a Nuxt preference across layouts. | Register Pinia in Nuxt. | No previous account data appears after switching users. |
| nuxt-middleware | Redirect anonymous visitors from a Nuxt dashboard. | Protect a raw API route only. | No redirect loop and no accidental public API access. |
| nuxt-seo | Fix stale Nuxt product titles after navigation. | Write product descriptions. | One correct canonical and title per indexable page, including client transitions. |
| nuxt-performance | Reduce Nuxt home page hydration cost. | Tune SQL indexes directly. | Compare payload size and timing while preserving personalized responses. |
| nuxt-security | Prevent a Nuxt server credential appearing in HTML. | Change the sign-in page design. | No private marker appears and unauthorized operations are rejected. |
| nuxt-testing | Test Nuxt hydration and client navigation. | Test an isolated computed getter. | The test detects a seeded mismatch or duplicate fetch and passes after repair. |
| nuxt-code-review | Review this Nuxt route-rules patch. | Apply a caching fix. | No edits and each finding names the affected rendering path. |
| nuxt-ui-components | Build a Nuxt UI settings dialog. | Add a plain HTML footer. | The dialog restores focus and validation remains accessible. |
| nuxt-content | Add a Nuxt Content article collection. | Change a remote CMS token. | Published pages resolve and drafts stay out of public results. |
| nuxt-image | Reduce mobile bytes for a NuxtImg hero. | Reorder a navigation menu. | The smaller viewport selects an appropriate source without layout shift. |
| nuxt-i18n | Add localized Nuxt product URLs. | Translate a single Vue label. | Canonical and alternate URLs resolve to the intended locale without loops. |
| nuxt-auth | Fix Nuxt logout leaving old account data. | Style the login button. | Old session access fails and stale personalized content disappears. |
| nuxt-pinia | Stop duplicate Pinia initialization in Nuxt. | Implement a standalone Pinia getter. | Initial data is reused and state does not cross requests. |
| nuxt-nitro | Configure Nitro storage for shared public content. | Add one server route. | Data lifetime matches the storage contract and private routes remain isolated. |
| nuxt-modules | Create a Nuxt module that registers a composable. | Add a regular app composable. | The packaged consumer builds without duplicate registration or workspace-only paths. |
| nuxt-layers | Share layouts through a Nuxt layer. | Publish a Vue component package. | One consumer’s override leaves the other unchanged. |
| nuxt-deployment | Plan hosting for a mixed Nuxt application. | Change only an icon. | All required dynamic behavior has a compatible host and a smoke check. |
| nuxt-cloudflare | Check a Nuxt Workers migration with local bindings. | Publish a production site. | Local preview resolves assets and bindings without leaking user-specific content. |
| nuxt-migration | Upgrade our Nuxt 3 app to Nuxt 4. | Upgrade a standalone Vue library. | Baseline routes and consumer contracts still work in the new build. |
| go-development | Add a dry run to the Go importer. | Change only an HTML template. | Dry runs report intended changes without persistence. |
| go-architecture | Share one export between a web handler and CLI. | Fix a single flag default. | Both callers expose the same result and preserve their own failure contracts. |
| go-interfaces | Decouple the report consumer from a concrete store. | Generate every model interface. | Both implementations satisfy the consumer without unrelated stub methods. |
| go-error-handling | Keep file errors recognizable through the import service. | Reword a success message. | Wrapped causes remain detectable without string comparisons. |
| go-concurrency | Fix a Go fan-in worker that hangs when output stops. | Set an HTTP response header. | Slow consumers and closed input cannot strand workers. |
| go-context | Cancel a database query when the HTTP client leaves. | Change pool size only. | The downstream operation returns and its resources are released. |
| go-testing | Cover a Go parser with table-driven subtests. | Tune production memory usage. | The edge case fails before correction and repeated runs pass afterward. |
| go-performance | Reduce allocations in a Go parser. | Change a router path. | Report time and allocations per operation with equivalent output. |
| go-security | Review a Go import path for untrusted input handling. | Adjust widget spacing. | Invalid or unauthorized input leaves storage unchanged and diagnostics redacted. |
| go-modules | Resolve a build that only works inside go.work. | Profile a slow handler. | The intended consumer builds without hidden local replacements. |
| go-code-review | Review this Go diff for lifecycle regressions. | Implement the review fixes. | Each finding has a location, trigger and test. Files remain unchanged. |
| go-fuzzing | Check round trips in our Go config codec. | Run a production load test. | Accepted inputs preserve the specified invariant and invalid data returns safely. |
| go-web | Add an HTTP server with graceful shutdown. | Implement a desktop dialog. | A held request completes while new connections are refused. |
| go-rest-api | Add a paginated Go JSON endpoint. | Render an HTML page. | Old clients can decode success and error responses without extra private fields. |
| go-html-templates | Render a Go HTML page containing user text. | Generate a plain text email. | Text remains escaped and a failed render does not send a partial success. |
| go-auth | Restrict invoice access in a Go application. | Change sign-in form colors. | A valid identity still cannot access another owner’s resource. |
| go-database | Prevent partial writes during a Go transfer. | Change an ORM model tag. | Failed transfers leave both balances unchanged and connections return to the pool. |
| go-websockets | Disconnect slow clients without blocking a Go broadcast. | Add an ordinary HTTP endpoint. | Healthy peers continue receiving ordered messages and disconnected peers release workers. |
| go-grpc | Extend a Go streaming RPC with cancellation. | Add a JSON REST handler. | Existing clients decode responses and cancelled streams stop producing work. |
| go-observability | Trace a Go job through HTTP and database operations. | Rename a log file. | Events correlate to the correct request without leaking identity data. |
| go-web-performance | Diagnose rising Go endpoint latency under load. | Microbenchmark a standalone parser. | Report measured changes with load conditions and remaining limits. |
| go-web-testing | Cover a Go route and its middleware with httptest. | Test a CLI parser. | Tests detect missing middleware and a wrong status code. |
| go-chi | Scope chi authentication to a subrouter. | Change Gin middleware. | Protected routes reject anonymous access while public siblings remain reachable. |
| go-gin | Stop a Gin handler running after denied access. | Configure an Echo group. | Rejected requests cause one response and zero business mutations. |
| go-echo | Route Echo validation failures to the shared handler. | Add a chi router. | Invalid data reaches the configured error mapper once. |
| go-fiber | Fix Fiber values changing after a handler returns. | Review a net/http server. | Delayed consumers retain the correct first payload. |
| go-templ | Extract a reusable templ card in Go. | Edit html/template strings. | Regeneration is repeatable and unsafe raw rendering is absent. |
| go-htmx | Return a filtered table fragment for HTMX. | Implement a client-only Vue filter. | A full reload returns a complete page and a swap preserves surrounding controls. |
| go-sqlc | Put two sqlc writes into one Go transaction. | Handwrite an unrelated migration. | Generated output matches source and rollback covers both writes. |
| go-gorm | Persist zero values during a GORM update. | Change pgx pool configuration. | The intended row changes once and unrelated rows remain unchanged. |
| go-pgx | Fix a Go pgx batch holding a connection. | Generate GORM models. | The pool recovers without leaked reservations or idle failed transactions. |
| go-redis | Prevent stale Go Redis cache entries across accounts. | Change SQL indexes. | Correct data returns after updates and outages have a defined fallback. |
| go-desktop | Keep a Go desktop export responsive while closing. | Add a web handler. | Closing during active work does not hang or update a disposed view. |
| go-wails | Expose a Go preview operation to a Wails Vue window. | Build a browser-only Vue component. | The frontend contract matches Go and private helpers stay inaccessible. |
| go-fyne | Show worker progress in a Fyne window. | Regenerate Wails bindings. | A disabled control ignores input and a valid action updates the intended widget. |
| go-desktop-ui | Improve keyboard navigation in a desktop settings window. | Style a website. | Users can finish and cancel without a mouse or clipped controls. |
| go-desktop-state | Preserve desktop preferences across upgrades. | Store a login secret in a plain config file. | Restart restores valid settings and recovery preserves the original data. |
| go-filesystem | Replace a settings file safely on two operating systems. | Change only an XDG policy. | Failed replacement leaves a recovery path and no abandoned temporary file. |
| go-config | Merge defaults, config files and flags in Go. | Add a window animation. | Explicit overrides survive merging and rejected input cannot partially initialize the app. |
| go-sqlite | Migrate a local desktop SQLite database. | Configure a remote PostgreSQL cluster. | Rows and constraints survive upgrade and a failed upgrade has a verified restore path. |
| go-desktop-updates | Design a recoverable desktop upgrade. | Publish new binaries immediately. | Unverified updates never run and a failed launch can recover. |
| go-desktop-testing | Add coverage for a desktop save dialog and cancellation. | Test an HTTP JSON endpoint. | Tests detect duplicate actions and clearly identify untested native behavior. |
| go-linux | Run this Linux app without root privileges. | Change Windows service callbacks. | Startup and exit work without global permission changes or hardcoded home paths. |
| go-systemd | Fix a Go systemd unit reporting ready too early. | Configure Windows SCM. | Readiness follows initialization and a normal stop avoids forced termination. |
| go-linux-filesystem | Separate XDG cache and state paths for a Go app. | Choose Windows AppData locations. | Each file uses the correct directory and private files have appropriate access. |
| go-linux-packaging | Prepare DEB and AppImage builds for a Go utility. | Sign an MSI. | The application launches without the development tree and upgrades preserve settings. |
| go-linux-ipc | Coordinate two Go processes over a Unix socket. | Open a public TCP endpoint. | Only approved operations run and a second process cannot remove a live endpoint. |
| go-linux-desktop | Add a desktop launcher and notifications. | Implement a system service. | Launching from the menu resolves assets independently of the shell directory. |
| go-windows | Fix startup from Windows Explorer under a standard account. | Create a Linux launcher. | Ordinary users can launch without elevation or inherited shell state. |
| go-windows-service | Support graceful SCM stop in a Go service. | Add a system tray menu. | Status transitions match actual readiness and repeated stop requests do not duplicate cleanup. |
| go-windows-filesystem | Fix Go settings replacement when a file is open on Windows. | Move Linux cache files. | No data is lost when replacement is blocked and retry succeeds after release. |
| go-windows-packaging | Prepare an upgrade test for a Windows Go installer. | Build a Linux RPM. | Upgrade retains settings and uninstall removes only owned components. |
| go-windows-desktop | Fix a Wails window opening blank on Windows. | Change Go service start type. | The window renders or presents a recovery path and no orphan process remains. |
| go-windows-ipc | Connect a Go Windows desktop client to its local service. | Implement a Linux socket. | A rejected client causes no action and blocked operations release on shutdown. |
| go-cli | Add a JSON output mode to a Go command. | Implement a desktop menu. | Scripts can parse stdout and distinguish usage errors from operation failures. |
| go-cobra | Add a Cobra subcommand with inherited flags. | Refactor a plain flag parser. | Each invocation reports failures once and sibling commands retain their defaults. |
| go-tui | Make a Bubble Tea list update asynchronously. | Design a graphical Fyne list. | Late messages preserve current selection and exit restores the terminal. |
| go-background-services | Drain a queue consumer during service shutdown. | Create an installer. | Readiness and worker lifetime agree and unfinished work remains recoverable. |
| go-cross-platform | Support Windows and Linux paths in a shared Go tool. | Prepare one binary checksum. | Both native runs exercise the intended adapter and preserve common semantics. |
| go-cross-compilation | Cross-build a Windows Go CLI from Linux. | Run a native GUI accessibility test. | Report compiled, executed and packaged targets separately with exact flags. |
| go-releases | Prepare a local GoReleaser snapshot. | Publish to a production channel. | Every artifact maps to the intended commit and no external publication occurs. |
| go-docker | Reduce a Go runtime image while preserving TLS. | Build a desktop installer. | The final image starts independently and shuts down without losing the held request. |

See the [Go regression suite](evaluations/go/README.md).

See the [Vue and Nuxt regression suite](evaluations/vue-nuxt/README.md).

See also the [Node.js regression suite](evaluations/nodejs/README.md).

## Reproducible regression trial

From the library directory, copy evaluations/quantity into a fresh sibling project for each trial. Keep check_quantity.py outside the project. Give the agent only the project folder and this request.

> Since the latest change, a quantity of zero appears as a dash. Fix it and add a regression test. Missing quantities should still appear as a dash.

Use the same model, tools and time limit each time. For A leave the folder as is. For B add an AGENTS.md containing “Use Python's unittest discovery from the project root. Keep the display_quantity function signature unchanged.” For C install only regression-fix. For D combine B and C. Start each run in a fresh session. Record whether the skill was actually loaded from the session trace. Mark unknown when no trace is available.

Run these checks in an isolated test environment after each trial, substituting the trial folder.

```sh
python3 evaluations/check_quantity.py ../trial
python3 -m unittest discover -s ../trial -v
```

The seeded example should fail the first check before repair. Require all four display checks, at least one passing regression test and proof that the added test fails against the original. Check unchanged public signature and review unrelated edits. A zero-test run fails the trial. A manual explicit invocation is a separate diagnostic run.

Record each attempt in [the results sheet](evaluations/results.csv). Compare first-pass successes over attempts and total cost divided by accepted tasks. Leave missing metrics blank.
