# Agent library · 0.5.0

A collection of 167 independent skills and 14 editable project instruction templates. The installer uses Python 3.10+ and the standard library. Run commands from this directory. Keep the library outside the project you are configuring.

## First install

Replace ../my-project with an existing project directory. Start with a preview.

```sh
python3 library.py validate
python3 library.py list
python3 library.py install ../my-project --profile engineering
```

Review the paths, then apply the same selection.

```sh
python3 library.py install ../my-project --profile engineering --apply
```

To select just one skill, use `python3 library.py install ../my-project --skill diff-review --apply`. Repeat either selector to combine choices. The installer copies whole skill directories into the target's .agents/skills/. It skips identical copies and stops before copying if any selected destination conflicts. A later filesystem error can leave earlier copies installed. Rerun after correcting the error.

## Choose a profile

| Profile | Included skills | Optional AGENTS.md template |
|---|---|---|
| engineering | feature-planning, regression-fix, diff-review | [Root](templates/root/AGENTS.md) |
| react-ts | ui-journey, test-generation, regression-fix | [Web](templates/web/AGENTS.md) |
| python-api | api-contract-change, test-generation, regression-fix | [API](templates/api/AGENTS.md) |
| postgres | postgres-migration, diff-review | [Database](templates/database/AGENTS.md) |
| maintenance | dependency-upgrade, safe-refactoring, documentation-sync | [Root](templates/root/AGENTS.md) |
| design | architecture-review, evidence-brief, feature-planning | [Root](templates/root/AGENTS.md) |
| laravel | laravel-development, laravel-eloquent, laravel-testing, laravel-security | [Laravel](templates/laravel/AGENTS.md) |
| laravel-api | laravel-api, laravel-security, laravel-testing | [Laravel](templates/laravel/AGENTS.md) |
| laravel-database | laravel-eloquent, laravel-migrations, laravel-performance | [Laravel](templates/laravel/AGENTS.md) |
| laravel-backend | laravel-architecture, laravel-queues, laravel-performance | [Laravel](templates/laravel/AGENTS.md) |
| laravel-review | laravel-code-review, laravel-security, laravel-performance | [Laravel](templates/laravel/AGENTS.md) |
| laravel-full | All ten core Laravel skills | [Laravel](templates/laravel/AGENTS.md) |
| nodejs | nodejs-development, nodejs-async, nodejs-testing, nodejs-security | [Node.js](templates/nodejs/AGENTS.md) |
| nodejs-ts | nodejs-development, nodejs-typescript, nodejs-modules, nodejs-testing | [Node.js](templates/nodejs/AGENTS.md) |
| nodejs-api | nodejs-api, nodejs-security, nodejs-error-handling, nodejs-testing | [Node.js](templates/nodejs/AGENTS.md) |
| nodejs-performance | nodejs-performance, nodejs-streams, nodejs-async | [Node.js](templates/nodejs/AGENTS.md) |
| nodejs-backend | nodejs-architecture, nodejs-async, nodejs-api, nodejs-error-handling | [Node.js](templates/nodejs/AGENTS.md) |
| nodejs-review | nodejs-code-review, nodejs-security, nodejs-performance | [Node.js](templates/nodejs/AGENTS.md) |
| nodejs-full | All twelve core Node.js skills | [Node.js](templates/nodejs/AGENTS.md) |
| vue | vue-development, vue-components, vue-reactivity, vue-testing | [Vue](templates/vue/AGENTS.md) |
| vue-ts | vue-typescript, vue-components, vue-composables | [Vue](templates/vue/AGENTS.md) |
| vue-ui | vue-components, vue-forms, vue-accessibility, vue-transitions | [Vue](templates/vue/AGENTS.md) |
| vue-state | vue-reactivity, vue-composables, vue-state-management | [Vue](templates/vue/AGENTS.md) |
| vue-performance | vue-performance, vue-reactivity | [Vue](templates/vue/AGENTS.md) |
| vue-review | vue-code-review, vue-security, vue-accessibility | [Vue](templates/vue/AGENTS.md) |
| vue-full | All twelve core Vue skills | [Vue](templates/vue/AGENTS.md) |
| nuxt | nuxt-development, nuxt-routing, nuxt-data-fetching, nuxt-ssr | [Nuxt](templates/nuxt/AGENTS.md) |
| nuxt-fullstack | nuxt-server, nuxt-middleware, nuxt-security, nuxt-data-fetching | [Nuxt](templates/nuxt/AGENTS.md) |
| nuxt-seo | nuxt-seo, nuxt-ssr, nuxt-performance | [Nuxt](templates/nuxt/AGENTS.md) |
| nuxt-frontend | nuxt-development, vue-components, vue-reactivity, vue-accessibility | [Nuxt](templates/nuxt/AGENTS.md) |
| nuxt-performance | nuxt-ssr, nuxt-data-fetching, nuxt-performance | [Nuxt](templates/nuxt/AGENTS.md) |
| nuxt-review | nuxt-code-review, nuxt-security, nuxt-ssr | [Nuxt](templates/nuxt/AGENTS.md) |
| nuxt-full | All twelve core Nuxt skills | [Nuxt](templates/nuxt/AGENTS.md) |
| laravel-vue | laravel-development, laravel-inertia, vue-inertia, vue-components, vue-forms | [Laravel](templates/laravel/AGENTS.md) |
| nuxt-nodejs | nuxt-server, nuxt-nitro, nodejs-async, nodejs-deployment | [Nuxt](templates/nuxt/AGENTS.md) |
| nuxt-cloudflare | nuxt-deployment, nuxt-nitro, nuxt-cloudflare | [Nuxt](templates/nuxt/AGENTS.md) |
| go | go-development, go-error-handling, go-context, go-testing | [go](templates/go/AGENTS.md) |
| go-web | go-web, go-html-templates, go-auth, go-web-testing | [go-web](templates/go-web/AGENTS.md) |
| go-api | go-web, go-rest-api, go-auth, go-database, go-web-testing | [go-web](templates/go-web/AGENTS.md) |
| go-fullstack | go-web, go-html-templates, go-templ, go-htmx, go-web-testing | [go-web](templates/go-web/AGENTS.md) |
| go-database | go-database, go-context, go-testing | [go](templates/go/AGENTS.md) |
| go-performance | go-performance, go-concurrency, go-context | [go](templates/go/AGENTS.md) |
| go-review | go-code-review, go-security, go-concurrency | [go](templates/go/AGENTS.md) |
| go-full | All twelve core Go skills | [go](templates/go/AGENTS.md) |
| go-desktop | go-desktop, go-desktop-ui, go-desktop-state, go-desktop-testing | [go-desktop](templates/go-desktop/AGENTS.md) |
| go-wails | go-desktop, go-wails, go-desktop-testing | [go-desktop](templates/go-desktop/AGENTS.md) |
| go-wails-vue | go-desktop, go-wails, vue-components, vue-composables, vue-testing | [go-desktop](templates/go-desktop/AGENTS.md) |
| go-fyne | go-desktop, go-fyne, go-desktop-ui, go-desktop-testing | [go-desktop](templates/go-desktop/AGENTS.md) |
| go-linux | go-linux, go-linux-filesystem, go-linux-desktop, go-linux-packaging | [go-linux](templates/go-linux/AGENTS.md) |
| go-windows | go-windows, go-windows-filesystem, go-windows-desktop, go-windows-packaging | [go-windows](templates/go-windows/AGENTS.md) |
| go-cross-platform | go-cross-platform, go-cross-compilation, go-config, go-filesystem | [go](templates/go/AGENTS.md) |
| go-cli | go-cli, go-config, go-error-handling, go-testing | [go-cli](templates/go-cli/AGENTS.md) |
| go-tui | go-cli, go-tui, go-context | [go-cli](templates/go-cli/AGENTS.md) |
| go-services | go-background-services, go-concurrency, go-context, go-observability | [go](templates/go/AGENTS.md) |
| go-linux-service | go-linux, go-systemd, go-background-services, go-linux-filesystem | [go-linux](templates/go-linux/AGENTS.md) |
| go-windows-service | go-windows, go-windows-service, go-background-services, go-windows-ipc | [go-windows](templates/go-windows/AGENTS.md) |
| go-release | go-releases, go-cross-compilation, go-cross-platform | [go](templates/go/AGENTS.md) |
| go-vue | go-rest-api, go-auth, vue-development, vue-components, vue-testing | [go-web](templates/go-web/AGENTS.md) |
| go-nuxt | go-rest-api, go-auth, nuxt-data-fetching, nuxt-ssr, nuxt-testing | [go-web](templates/go-web/AGENTS.md) |
| go-postgres | go-database, go-pgx, postgres-migration | [go-web](templates/go-web/AGENTS.md) |
| go-docker | go-web, go-docker, go-background-services | [go-web](templates/go-web/AGENTS.md) |

Profiles select general workflows relevant to each stack. Templates carry the local technology details. Merge useful lines into your project's AGENTS.md after replacing bracketed values with verified paths and commands. The installer leaves all AGENTS.md files untouched.

Open a fresh session in the project and try a [selection test](evaluation.md). To explicitly invoke one skill in Codex, try “Use $diff-review to review this patch for regressions.” For updates, compare the installed directory against the new release and merge any changes in version control. To uninstall, remove only the installed folders you selected after checking for local edits.

## Go on Linux and Windows

Start with the [Go working agreement](templates/go/AGENTS.md). Merge the relevant [web](templates/go-web/AGENTS.md), [desktop](templates/go-desktop/AGENTS.md), [CLI](templates/go-cli/AGENTS.md), [Linux](templates/go-linux/AGENTS.md) or [Windows](templates/go-windows/AGENTS.md) guidance where it applies. Match commands to the target project. The installer leaves existing AGENTS.md files alone.

Preview one selection from the library directory. Append --apply to install it.

```sh
python3 library.py install ../app --profile go-web --skill go-chi
python3 library.py install ../app --profile go-wails-vue --profile go-cross-platform
python3 library.py install ../app --profile go-fyne --profile go-linux --profile go-windows
python3 library.py install ../app --profile go-linux-service --profile go-windows-service
```

The go-full profile installs the twelve shared skills. Choose a framework or database skill individually for the stack you use. Profiles copy instructions and reference files only. They install no compilers, runtime dependencies, system services or signing tools.

See the [native test matrix and desktop checks](evaluations/go/README.md) and [sources](SOURCES.md).

### Shared Go skills

- [go-development](skills/go-development/SKILL.md) · Implement an idiomatic Go feature
- [go-architecture](skills/go-architecture/SKILL.md) · Share Go logic across applications
- [go-interfaces](skills/go-interfaces/SKILL.md) · Design small Go interfaces
- [go-error-handling](skills/go-error-handling/SKILL.md) · Preserve Go error chains
- [go-concurrency](skills/go-concurrency/SKILL.md) · Coordinate goroutines and channels
- [go-context](skills/go-context/SKILL.md) · Propagate Go cancellation and deadlines
- [go-testing](skills/go-testing/SKILL.md) · Write deterministic Go tests
- [go-performance](skills/go-performance/SKILL.md) · Profile Go allocations and CPU
- [go-security](skills/go-security/SKILL.md) · Protect Go application boundaries
- [go-modules](skills/go-modules/SKILL.md) · Maintain Go modules and workspaces
- [go-code-review](skills/go-code-review/SKILL.md) · Review a Go patch without editing
- [go-fuzzing](skills/go-fuzzing/SKILL.md) · Exercise a local Go parser with fuzz tests

### Web applications

- [go-web](skills/go-web/SKILL.md) · Build a net/http application
- [go-rest-api](skills/go-rest-api/SKILL.md) · Maintain Go JSON API contracts
- [go-html-templates](skills/go-html-templates/SKILL.md) · Render contextual HTML safely in Go
- [go-auth](skills/go-auth/SKILL.md) · Enforce Go session and object authorization
- [go-database](skills/go-database/SKILL.md) · Manage database/sql queries and transactions
- [go-websockets](skills/go-websockets/SKILL.md) · Manage Go WebSocket connections
- [go-grpc](skills/go-grpc/SKILL.md) · Evolve Go gRPC contracts
- [go-observability](skills/go-observability/SKILL.md) · Instrument Go requests and jobs
- [go-web-performance](skills/go-web-performance/SKILL.md) · Measure Go HTTP bottlenecks
- [go-web-testing](skills/go-web-testing/SKILL.md) · Test Go handlers and middleware

### Web and data integrations

- [go-chi](skills/go-chi/SKILL.md) · Compose chi middleware and routes
- [go-gin](skills/go-gin/SKILL.md) · Implement Gin request flows
- [go-echo](skills/go-echo/SKILL.md) · Test Echo handlers and error mapping
- [go-fiber](skills/go-fiber/SKILL.md) · Maintain Fiber request lifetimes
- [go-templ](skills/go-templ/SKILL.md) · Build typed HTML with templ
- [go-htmx](skills/go-htmx/SKILL.md) · Serve HTMX fragments from Go
- [go-sqlc](skills/go-sqlc/SKILL.md) · Change generated sqlc queries
- [go-gorm](skills/go-gorm/SKILL.md) · Review GORM persistence semantics
- [go-pgx](skills/go-pgx/SKILL.md) · Manage PostgreSQL access with pgx
- [go-redis](skills/go-redis/SKILL.md) · Maintain Redis integration in Go

### Desktop applications

- [go-desktop](skills/go-desktop/SKILL.md) · Coordinate a Go desktop lifecycle
- [go-wails](skills/go-wails/SKILL.md) · Maintain Wails services and bindings
- [go-fyne](skills/go-fyne/SKILL.md) · Build responsive Fyne interfaces
- [go-desktop-ui](skills/go-desktop-ui/SKILL.md) · Verify Go desktop usability
- [go-desktop-state](skills/go-desktop-state/SKILL.md) · Persist Go application preferences
- [go-filesystem](skills/go-filesystem/SKILL.md) · Implement portable Go file operations
- [go-config](skills/go-config/SKILL.md) · Load Go configuration predictably
- [go-sqlite](skills/go-sqlite/SKILL.md) · Operate an embedded Go SQLite store
- [go-desktop-updates](skills/go-desktop-updates/SKILL.md) · Plan verified desktop updates
- [go-desktop-testing](skills/go-desktop-testing/SKILL.md) · Test Go desktop workflows

### Linux

- [go-linux](skills/go-linux/SKILL.md) · Integrate Go applications with Linux
- [go-systemd](skills/go-systemd/SKILL.md) · Coordinate systemd service readiness
- [go-linux-filesystem](skills/go-linux-filesystem/SKILL.md) · Place Linux user and runtime files
- [go-linux-packaging](skills/go-linux-packaging/SKILL.md) · Package Linux desktop releases
- [go-linux-ipc](skills/go-linux-ipc/SKILL.md) · Design local Linux application IPC
- [go-linux-desktop](skills/go-linux-desktop/SKILL.md) · Integrate with the Linux desktop

### Windows

- [go-windows](skills/go-windows/SKILL.md) · Integrate Go applications with Windows
- [go-windows-service](skills/go-windows-service/SKILL.md) · Handle Windows service controls
- [go-windows-filesystem](skills/go-windows-filesystem/SKILL.md) · Handle Windows paths and sharing
- [go-windows-packaging](skills/go-windows-packaging/SKILL.md) · Plan MSI or MSIX distribution
- [go-windows-desktop](skills/go-windows-desktop/SKILL.md) · Verify Windows desktop integration
- [go-windows-ipc](skills/go-windows-ipc/SKILL.md) · Scope Windows named pipe access

### Commands and delivery

- [go-cli](skills/go-cli/SKILL.md) · Design a scriptable Go command
- [go-cobra](skills/go-cobra/SKILL.md) · Extend Cobra command trees
- [go-tui](skills/go-tui/SKILL.md) · Build a Bubble Tea terminal interface
- [go-background-services](skills/go-background-services/SKILL.md) · Supervise long-running Go work
- [go-cross-platform](skills/go-cross-platform/SKILL.md) · Separate portable Go logic from OS adapters
- [go-cross-compilation](skills/go-cross-compilation/SKILL.md) · Build Go artifacts for another target
- [go-releases](skills/go-releases/SKILL.md) · Verify Go release artifacts
- [go-docker](skills/go-docker/SKILL.md) · Package a Go service in a container

## Vue 3.5 and Nuxt 4

Choose the [Vue template](templates/vue/AGENTS.md) for standalone components or the [Nuxt template](templates/nuxt/AGENTS.md) for a Nuxt application. Check the installed minor, rendering mode and deployment adapter first. Preview before applying.

```sh
python3 library.py install ../app --profile vue-ts --skill vue-pinia
python3 library.py install ../app --profile nuxt --profile nuxt-frontend --skill nuxt-ui-components
python3 library.py install ../app --profile nuxt --profile nuxt-frontend --skill nuxt-ui-components --apply
```

Each full profile includes its twelve core workflows. Optional extensions are selected by narrower profiles or individually. The nuxt-ui-components name leaves the official nuxt-ui skill available. Review existing skills for overlapping triggers.

### Combined profiles

- **laravel-vue** pairs server-side Inertia contracts with Vue form and component behavior. Start with the Laravel template and merge relevant Vue guidance under the frontend directory.
- **nuxt-nodejs** combines Nitro server work with Node cancellation and process shutdown. Use the Nuxt template and add Node guidance where the application owns the server process.
- **nuxt-cloudflare** combines Nuxt deployment, Nitro and local Workers or Pages verification. Keep the Nuxt template and check adapter support before assuming Node APIs.

The [regression fixture](evaluations/vue-nuxt/README.md) uses real Vue SSR and a production Nuxt server with Chromium. The [sources](SOURCES.md) describe scope and attribution.

### Vue core

- [vue-development](skills/vue-development/SKILL.md) · Build a Vue feature
- [vue-components](skills/vue-components/SKILL.md) · Design component contracts
- [vue-composition-api](skills/vue-composition-api/SKILL.md) · Manage setup and lifecycle
- [vue-reactivity](skills/vue-reactivity/SKILL.md) · Diagnose reactive updates
- [vue-composables](skills/vue-composables/SKILL.md) · Extract a reusable composable
- [vue-typescript](skills/vue-typescript/SKILL.md) · Type a Vue component boundary
- [vue-state-management](skills/vue-state-management/SKILL.md) · Choose Vue state ownership
- [vue-forms](skills/vue-forms/SKILL.md) · Validate and submit Vue forms
- [vue-performance](skills/vue-performance/SKILL.md) · Profile Vue rendering
- [vue-testing](skills/vue-testing/SKILL.md) · Test Vue component behavior
- [vue-accessibility](skills/vue-accessibility/SKILL.md) · Verify accessible Vue interactions
- [vue-code-review](skills/vue-code-review/SKILL.md) · Review a Vue diff

### Vue extensions

- [vue-pinia](skills/vue-pinia/SKILL.md) · Build Pinia stores
- [vue-router](skills/vue-router/SKILL.md) · Handle Vue Router navigation
- [vue-vueuse](skills/vue-vueuse/SKILL.md) · Integrate VueUse utilities
- [vue-vite](skills/vue-vite/SKILL.md) · Configure a Vue Vite build
- [vue-vitest](skills/vue-vitest/SKILL.md) · Configure Vitest for Vue
- [vue-i18n](skills/vue-i18n/SKILL.md) · Localize Vue components
- [vue-options-api](skills/vue-options-api/SKILL.md) · Maintain Options API components
- [vue-transitions](skills/vue-transitions/SKILL.md) · Coordinate Vue transitions
- [vue-inertia](skills/vue-inertia/SKILL.md) · Connect Laravel and Vue through Inertia
- [vue-security](skills/vue-security/SKILL.md) · Review Vue rendering safety

### Nuxt core

- [nuxt-development](skills/nuxt-development/SKILL.md) · Build a Nuxt application feature
- [nuxt-routing](skills/nuxt-routing/SKILL.md) · Implement file-based routes
- [nuxt-data-fetching](skills/nuxt-data-fetching/SKILL.md) · Reuse SSR payload data
- [nuxt-ssr](skills/nuxt-ssr/SKILL.md) · Resolve hydration mismatches
- [nuxt-server](skills/nuxt-server/SKILL.md) · Implement Nitro request handlers
- [nuxt-state-management](skills/nuxt-state-management/SKILL.md) · Scope serialized Nuxt state
- [nuxt-middleware](skills/nuxt-middleware/SKILL.md) · Control navigation with Nuxt middleware
- [nuxt-seo](skills/nuxt-seo/SKILL.md) · Verify server-rendered metadata
- [nuxt-performance](skills/nuxt-performance/SKILL.md) · Measure Nuxt delivery costs
- [nuxt-security](skills/nuxt-security/SKILL.md) · Audit Nuxt server boundaries
- [nuxt-testing](skills/nuxt-testing/SKILL.md) · Test a Nuxt application
- [nuxt-code-review](skills/nuxt-code-review/SKILL.md) · Review Nuxt changes

### Nuxt extensions

- [nuxt-ui-components](skills/nuxt-ui-components/SKILL.md) · Integrate Nuxt UI components
- [nuxt-content](skills/nuxt-content/SKILL.md) · Query Nuxt Content collections
- [nuxt-image](skills/nuxt-image/SKILL.md) · Optimize Nuxt images
- [nuxt-i18n](skills/nuxt-i18n/SKILL.md) · Verify localized Nuxt routes
- [nuxt-auth](skills/nuxt-auth/SKILL.md) · Maintain Nuxt session flows
- [nuxt-pinia](skills/nuxt-pinia/SKILL.md) · Hydrate Pinia in Nuxt
- [nuxt-nitro](skills/nuxt-nitro/SKILL.md) · Configure Nitro runtime behavior
- [nuxt-modules](skills/nuxt-modules/SKILL.md) · Build a reusable Nuxt module
- [nuxt-layers](skills/nuxt-layers/SKILL.md) · Compose Nuxt layers
- [nuxt-deployment](skills/nuxt-deployment/SKILL.md) · Prepare a Nuxt deployment
- [nuxt-cloudflare](skills/nuxt-cloudflare/SKILL.md) · Run Nuxt on Cloudflare
- [nuxt-migration](skills/nuxt-migration/SKILL.md) · Upgrade a Nuxt application

## Node.js 22, 24 and 26

Use the [application template](templates/nodejs/AGENTS.md) in the owning project or workspace. Match the actual package manager and runtime. Preview a TypeScript service with Fastify, then apply the same selection.

```sh
python3 library.py install ../app --profile nodejs-ts --skill nodejs-fastify
python3 library.py install ../app --profile nodejs-ts --skill nodejs-fastify --apply
```

For a NestJS API with Prisma, combine --profile nodejs-api with --skill nodejs-nestjs and --skill nodejs-prisma. Review existing official Nest skills for overlap. Installing a skill only copies guidance. It does not install npm packages.

### Core workflows

- [nodejs-development](skills/nodejs-development/SKILL.md) · Implement a Node.js feature
- [nodejs-typescript](skills/nodejs-typescript/SKILL.md) · Verify TypeScript execution and types
- [nodejs-async](skills/nodejs-async/SKILL.md) · Bound concurrent asynchronous work
- [nodejs-testing](skills/nodejs-testing/SKILL.md) · Isolate Node.js tests
- [nodejs-security](skills/nodejs-security/SKILL.md) · Protect Node.js trust boundaries
- [nodejs-api](skills/nodejs-api/SKILL.md) · Maintain Node.js HTTP contracts
- [nodejs-modules](skills/nodejs-modules/SKILL.md) · Resolve ESM and CommonJS entry points
- [nodejs-performance](skills/nodejs-performance/SKILL.md) · Measure event-loop and memory pressure
- [nodejs-streams](skills/nodejs-streams/SKILL.md) · Preserve backpressure and cancel pipelines
- [nodejs-error-handling](skills/nodejs-error-handling/SKILL.md) · Route asynchronous failures
- [nodejs-architecture](skills/nodejs-architecture/SKILL.md) · Separate Node.js application lifecycles
- [nodejs-code-review](skills/nodejs-code-review/SKILL.md) · Review a Node.js patch

### Optional Node.js extensions

Select these individually with --skill. The nodejs-full profile contains only the core workflows.

- [nodejs-express](skills/nodejs-express/SKILL.md) · Handle Express middleware and errors
- [nodejs-fastify](skills/nodejs-fastify/SKILL.md) · Scope Fastify plugins and schemas
- [nodejs-nestjs](skills/nodejs-nestjs/SKILL.md) · Wire NestJS features and tests
- [nodejs-hono](skills/nodejs-hono/SKILL.md) · Run Hono on the Node adapter
- [nodejs-prisma](skills/nodejs-prisma/SKILL.md) · Preserve Prisma transaction boundaries
- [nodejs-drizzle](skills/nodejs-drizzle/SKILL.md) · Validate Drizzle queries and migrations
- [nodejs-mongodb](skills/nodejs-mongodb/SKILL.md) · Scope MongoDB operations
- [nodejs-redis](skills/nodejs-redis/SKILL.md) · Manage Node Redis cache state
- [nodejs-bullmq](skills/nodejs-bullmq/SKILL.md) · Make BullMQ retries idempotent
- [nodejs-observability](skills/nodejs-observability/SKILL.md) · Trace Node.js requests across async work
- [nodejs-deployment](skills/nodejs-deployment/SKILL.md) · Drain a Node.js service
- [nodejs-monorepo](skills/nodejs-monorepo/SKILL.md) · Verify workspace boundaries
- [nodejs-package-management](skills/nodejs-package-management/SKILL.md) · Reproduce package installations
- [nodejs-websockets](skills/nodejs-websockets/SKILL.md) · Manage Node WebSocket sessions
- [nodejs-worker-threads](skills/nodejs-worker-threads/SKILL.md) · Offload CPU-heavy Node.js work

Run the [seven regression scenarios](evaluations/nodejs/README.md) with `node --test evaluations/nodejs/check.test.mjs`. See [sources](SOURCES.md) for attribution.

## Laravel 12 and 13

Start with the [Laravel template](templates/laravel/AGENTS.md) and a small profile. Choose one installation method per application. The following previews include the optional Livewire skill. Append --apply after reviewing the paths.

```sh
python3 library.py install ../app --profile laravel --skill laravel-livewire
python3 library.py install ../app --profile laravel --skill laravel-livewire --target boost
```

The default target writes directly to .agents/skills. The Boost target writes source folders to .ai/skills. In a Boost-enabled application, review installed package skills for name collisions first. Merge useful template text into .ai/guidelines/team.md, then run the application's php artisan boost:update and inspect the generated changes. Use boost:install to configure guidelines on initial setup. Neither target edits AGENTS.md or runs Artisan. Boost may override built-in skills with matching names. The installer checks both local directories for differences but cannot detect every package-provided skill or custom output path.

### Core workflows

- [laravel-development](skills/laravel-development/SKILL.md)
- [laravel-eloquent](skills/laravel-eloquent/SKILL.md)
- [laravel-testing](skills/laravel-testing/SKILL.md)
- [laravel-security](skills/laravel-security/SKILL.md)
- [laravel-api](skills/laravel-api/SKILL.md)
- [laravel-migrations](skills/laravel-migrations/SKILL.md)
- [laravel-performance](skills/laravel-performance/SKILL.md)
- [laravel-queues](skills/laravel-queues/SKILL.md)
- [laravel-architecture](skills/laravel-architecture/SKILL.md)
- [laravel-code-review](skills/laravel-code-review/SKILL.md)

### Optional extensions

Install these individually with --skill when the application uses the corresponding stack or conventions. They are excluded from laravel-full.

- [laravel-blade](skills/laravel-blade/SKILL.md)
- [laravel-deployment](skills/laravel-deployment/SKILL.md)
- [laravel-filament](skills/laravel-filament/SKILL.md)
- [laravel-horizon](skills/laravel-horizon/SKILL.md)
- [laravel-inertia](skills/laravel-inertia/SKILL.md)
- [laravel-livewire](skills/laravel-livewire/SKILL.md)
- [laravel-multitenancy](skills/laravel-multitenancy/SKILL.md)
- [laravel-octane](skills/laravel-octane/SKILL.md)
- [laravel-sanctum](skills/laravel-sanctum/SKILL.md)
- [laravel-spatie](skills/laravel-spatie/SKILL.md)

See the [Eloquent regression trial](evaluations/laravel/README.md), [selection prompts](evaluation.md) and [sources](SOURCES.md).

## Maintain the library

Run `python3 -m unittest -v` before committing. The GitHub Actions workflow runs the same tests and validation on push and pull request. Review imported material before use. The installer copies supporting files too.

To add a skill, copy a skill folder, rename it and update its matching name. This library uses a restricted YAML layout with a single JSON-quoted description line and a numbered procedure. Add one evaluation row and optionally assign the skill to a profile in profiles.json. Test both automatic selection and explicit invocation. Record results with the release tag. Keep behavioral evidence separate from installer test results.

See [research and design rationale](Research.md) for sources and the evaluation plan.
