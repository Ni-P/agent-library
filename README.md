# Agent library · 0.1.0

A collection of 12 independent skills and four editable project instruction templates. The installer uses Python 3.10+ and the standard library. Run commands from this directory. Keep the library outside the project you are configuring.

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

Profiles select general workflows relevant to each stack. Templates carry the local technology details. Merge useful lines into your project's AGENTS.md after replacing bracketed values with verified paths and commands. The installer leaves all AGENTS.md files untouched.

Open a fresh session in the project and try a [selection test](evaluation.md). To explicitly invoke one skill in Codex, try “Use $diff-review to review this patch for regressions.” For updates, compare the installed directory against the new release and merge any changes in version control. To uninstall, remove only the installed folders you selected after checking for local edits.

## Maintain the library

Run `python3 -m unittest -v` before committing. The GitHub Actions workflow runs the same tests and validation on push and pull request. Review imported material before use. The installer copies supporting files too.

To add a skill, copy a skill folder, rename it and update its matching name. This library uses a restricted YAML layout with a single JSON-quoted description line and a numbered procedure. Add one evaluation row and assign the skill to a profile in profiles.json. Test both automatic selection and explicit invocation. Record results with the release tag. Keep behavioral evidence separate from installer test results.

See [research and design rationale](Research.md) for sources and the evaluation plan.
