# Agent library · 0.2.0

A collection of 32 independent skills and five editable project instruction templates. The installer uses Python 3.10+ and the standard library. Run commands from this directory. Keep the library outside the project you are configuring.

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

Profiles select general workflows relevant to each stack. Templates carry the local technology details. Merge useful lines into your project's AGENTS.md after replacing bracketed values with verified paths and commands. The installer leaves all AGENTS.md files untouched.

Open a fresh session in the project and try a [selection test](evaluation.md). To explicitly invoke one skill in Codex, try “Use $diff-review to review this patch for regressions.” For updates, compare the installed directory against the new release and merge any changes in version control. To uninstall, remove only the installed folders you selected after checking for local edits.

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
