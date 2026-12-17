# Laravel sources and licensing

The Laravel templates, procedures, examples and evaluation fixture were written for this collection. The links below credit sources consulted for design and framework behavior. No external skill bundles or vendor code are distributed here.

- [Laravel Boost documentation](https://laravel.com/php/docs/13.x/boost) describes package discovery, custom guidelines and skill precedence. Check the installed Boost version before refreshing files.
- [Laravel Boost](https://github.com/laravel/boost) and its [Laravel guidance](https://github.com/laravel/boost/tree/main/.ai/laravel) informed the distinction between short project guidance and workflow references. The upstream laravel-best-practices skill declares MIT.
- [Spatie Boost guidelines](https://github.com/spatie/boost-spatie-guidelines) informed optional style guidance. The upstream spatie-laravel-php-standards skill declares MIT.
- [Laravel 12](https://laravel.com/php/docs/12.x) and [Laravel 13](https://laravel.com/php/docs/13.x) provide framework references. Each skill links to its topic or upstream package. Verify installed majors for Livewire, Filament, Inertia and tenancy packages independently.
- Composer retrieves Illuminate Database for the isolated regression checks. Dependency licenses remain with their respective projects.

The upstream licenses apply to their own materials. This document does not grant a license for this repository. Before redistributing upstream files, review their exact revision and preserve required notices.

# Node.js sources and licensing

The Node.js application template, workflows, examples and regression checks are original material. Upstream skills are reading references. No third-party skill or dependency bundle is included.

- The [Node.js release schedule](https://github.com/nodejs/Release/blob/main/schedule.json) informs the test matrix. The [runtime documentation](https://nodejs.org/api/) covers streams, cancellation, package resolution and workers. Check the deployed minor before using version-sensitive features.
- [Node.js contributor instructions](https://github.com/nodejs/node/blob/main/AGENTS.md) address the runtime repository. This collection targets application developers.
- [Matteo Collina’s collection](https://github.com/mcollina/skills) informed the separation of runtime and Fastify concerns. [Official NestJS skills](https://github.com/nestjs/agent-skills) provide deeper framework-specific recipes.
- Each extension links to its relevant framework, driver or tool documentation. Check the upstream license and preserve notices before copying upstream material. This attribution does not change repository licensing.

# Vue and Nuxt sources and licensing

The Vue and Nuxt workflows, examples, templates and regression fixture are original. Each workflow links to documentation for its subject. The fixture pins [Vue 3.5.47](https://github.com/vuejs/core/releases/tag/v3.5.47) and [Nuxt 4.7.1](https://github.com/nuxt/nuxt/releases/tag/v4.7.1). Check application versions before applying advice.

- The [Vue guide](https://vuejs.org/guide/) and [Nuxt 4 documentation](https://nuxt.com/docs/4.x) are primary references for reactivity, SSR and data loading.
- [vuejs-ai/skills](https://github.com/vuejs-ai/skills) is a community experiment. [Anthony Fu’s collection](https://github.com/antfu/skills) includes generated material that can target different framework versions. Both informed topic selection.
- The [official Nuxt UI skill](https://github.com/nuxt/ui/blob/main/skills/nuxt-ui/SKILL.md) covers component APIs. The optional nuxt-ui-components workflow focuses on application integration and verification.
- [Cloudflare’s Nuxt deployment guidance](https://developers.cloudflare.com/workers/static-assets/migration-guides/vercel-to-workers/nuxt/) informs the Workers compatibility checks.

No upstream skill bundle is redistributed. The npm lockfile records fixture dependencies. Their licenses remain with their respective projects.

# Go sources and licensing

The Go workflows, templates and fixtures are original. Each workflow links to a relevant upstream reference. The [Go review guide](https://go.dev/wiki/CodeReviewComments), [module layout guidance](https://go.dev/doc/modules/layout) and [race detector documentation](https://go.dev/doc/articles/race_detector) inform shared practices.

- [Community Go skills](https://github.com/eduardo-sl/go-agent-skills) informed topic selection. No upstream skill bundle is included.
- [Wails](https://github.com/wailsapp/wails) maintains separate v2 and v3 instructions. The binding test uses v3.1.0 in server mode.
- [Fyne](https://docs.fyne.io/started/testing/) provides a test driver. The widget fixture uses v2.8.5.
- [XDG](https://specifications.freedesktop.org/basedir-spec/latest/), [systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) and [Windows service APIs](https://pkg.go.dev/golang.org/x/sys/windows/svc) inform platform-specific guidance.

Desktop fixture dependencies are recorded in separate go.mod and go.sum files and retain upstream licensing. This collection does not redistribute their source trees.
