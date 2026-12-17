# Agent library · 0.3.0

A collection of 59 independent skills and six editable project instruction templates. The installer uses Python 3.10+ and the standard library. Run commands from this directory. Keep the library outside the project you are configuring.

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

Profiles select general workflows relevant to each stack. Templates carry the local technology details. Merge useful lines into your project's AGENTS.md after replacing bracketed values with verified paths and commands. The installer leaves all AGENTS.md files untouched.

Open a fresh session in the project and try a [selection test](evaluation.md). To explicitly invoke one skill in Codex, try “Use $diff-review to review this patch for regressions.” For updates, compare the installed directory against the new release and merge any changes in version control. To uninstall, remove only the installed folders you selected after checking for local edits.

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
