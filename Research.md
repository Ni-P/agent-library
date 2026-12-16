# A practical library for coding agents

**Keep the library broad and each project’s active set small.** Start by identifying a mistake the agent has made twice, such as using the wrong test database. Put the correct target in project instructions. If the task requires a sequence of decisions, such as planning a safe backfill, give it a skill. If a check can reliably fail a build, implement it in tests or CI.

This collection assumes Codex for installation. The skill files follow the open Agent Skills format. Other clients can differ in where they search, how they combine instructions and when they activate skills.

## What the evidence says

| Evidence | Observed result | Decision for this library |
|---|---|---|
| [Evaluating AGENTS.md, v3](https://arxiv.org/abs/2602.11988v3) | Across two coding task settings, repository context files generally failed to improve success and increased average inference cost by over 20%. Repository overviews were particularly unhelpful. | Delete generic tours. Retain facts that change what an agent does, such as a required generator or a misleading test default. |
| [SkillsBench, v4](https://arxiv.org/abs/2602.12670v4) | Across 87 tasks, eight domains and 18 model and agent configurations, curated skills raised average pass rates from 33.9% to 50.5%. Focused sets of up to three modules did better than larger bundles. | Start with one recurring workflow and measure the result. Three is a study observation, not a universal limit. |
| [Vercel’s Next.js evaluation](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) | Baseline and default skill both scored 53%. Explicit skill instructions reached 79%, and an embedded documentation index reached 100%. The default skill went unused in 56% of cases. | Put a short pointer to frequently needed, version-specific documentation in the relevant AGENTS.md. Test whether optional procedures actually activate. |

The studies ask different questions. A repository overview can duplicate what the agent can discover cheaply. A compact index can point to information the model lacks. A procedure can contribute expertise, provided the agent opens it. The Next.js result comes from a vendor’s specific benchmark. The two research papers are preprints. None measures these starter files or predicts your savings.

## Where each kind of guidance belongs

| Need | Put it here | Example |
|---|---|---|
| Stable project constraint | Root AGENTS.md | The schema is authoritative and generated clients must be refreshed together. |
| Technology-specific exception | Component AGENTS.md | The Python service uses a separate integration fixture. |
| Repeated sequence of decisions | A named SKILL.md | Compare old and new consumers when changing a response. |
| Long or changing detail | A linked reference | Versioned database locking guidance or design-system examples. |
| Enforceable invariant | Test, linter, CI or permission control | Reject stale generated files or deny production writes. |
| One-time preference | Task prompt | Limit this change to the billing endpoint. |

[Codex project instructions](https://developers.openai.com/codex/guides/agents-md/) use the plural **AGENTS.md**. Codex builds a chain from the project root toward the starting directory. Closer instructions take precedence. An AGENTS.override.md takes priority over AGENTS.md in the same directory. The combined project instruction budget defaults to 32 KiB. Treat that as a ceiling. When starting from the root, explicitly point to component guidance needed for cross-directory work.

[Codex skills](https://developers.openai.com/codex/skills/) use progressive disclosure. The agent sees identifying information first and reads the full procedure on selection. Repository discovery checks .agents/skills along the path from the working directory up to the repository root. A large catalog still adds descriptions and opportunities for ambiguous matches.

## Install a small pilot

1. Keep this archive as a separate library. Pick one project and merge relevant lines from templates/root/AGENTS.md into its existing AGENTS.md. Replace every bracketed value using the actual project and CI configuration. Delete irrelevant lines. Verify each command locally.
2. Select a component template only where its assumptions hold. For a React application in apps/web, adapt templates/web/AGENTS.md at apps/web/AGENTS.md. For a Python service use templates/api. For a PostgreSQL migration directory use templates/database. These are illustrative stacks.
3. Copy an entire chosen folder from skills/ into the project's .agents/skills/ directory. Preserve the folder name. For example, the resulting file should be .agents/skills/regression-fix/SKILL.md. Check for existing names before copying.
4. Start a fresh Codex session in the intended directory. Ask it to summarize the applicable instructions and available skills. Try the prompts in evaluation.md. Then explicitly invoke $regression-fix on the same bug to compare.
5. Keep the smallest combination that improves your results. If a procedure is mandatory, enforce its critical checks independently.

| Starting point | First skill to try | Add when needed |
|---|---|---|
| Mixed maintenance backlog | regression-fix | diff-review for independent reviews |
| React or TypeScript frontend | ui-journey | regression-fix for reproducible failures |
| Python or other API service | api-contract-change | postgres-migration for persistence changes |
| Database work | postgres-migration | A separate query tuning workflow if slow reads recur |
| Technical research | evidence-brief | A domain reference with your decision criteria |

## Examples worth studying

| Maintainer | Pattern to borrow | Adaptation |
|---|---|---|
| [Vercel React guidance](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | Individual performance rules with references | Select rules tied to measured bottlenecks in your app. |
| [Supabase Postgres guidance](https://github.com/supabase/agent-skills/blob/main/skills/supabase-postgres-best-practices/SKILL.md) | Topic-specific references for indexing and schema decisions | Check engine version and workload before applying a recommendation. |
| [Anthropic web testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | A helper script handles local server lifecycle | Reuse the project's existing test harness where possible. |

These are reading recommendations. The included skills are original Markdown procedures. Before importing third-party material, review the license, pin a revision, inspect scripts and network access, and run in a disposable environment with minimal permissions. Keep credentials outside the collection.

## Extend and maintain

Follow the [Agent Skills specification](https://agentskills.io/specification) and [authoring guidance](https://agentskills.io/skill-creation/best-practices). Use a lowercase hyphenated directory name matching the YAML name field, up to 64 characters. Write a description of 1–1024 characters explaining the task and when to use it. Include a nearby exclusion if two workflows overlap. Keep the main instructions short. Move occasional details to references/, reusable templates to assets/ and reviewed automation to scripts/ when it improves reliability.

For each addition, record the motivating failure, owner, tested versions, source links and last successful evaluation in the library catalog. Recheck after changes to models, tools, project commands or major dependencies. Merge overlapping triggers and retire guidance that adds cost without measurable benefit.

## Measure impact

Use a sample of recent tasks with known acceptance checks, including easy cases where extra guidance could waste time. Compare four conditions on identical clean snapshots with the same model, tools, permissions and time budget.

| Run | Project guidance | Candidate skill |
|---|---|---|
| A | Existing baseline | Absent |
| B | Baseline plus candidate instructions | Absent |
| C | Existing baseline | Available for automatic selection |
| D | Baseline plus candidate instructions | Available for automatic selection |

Repeat noisy cases and vary run order. Keep acceptance checks outside the agent prompt. Record first-pass success, regressions, elapsed time, cost per accepted task, human corrections and skill selection. For selection, count both missed relevant requests and activations on unrelated requests. If explicit invocation succeeds where automatic selection fails, revise the description before expanding the procedure. If both fail, inspect the workflow and fixture.

A sensible adoption rule is to reject new critical regressions and favor higher verified success. When success is tied, prefer lower total cost including review time. Report counts alongside percentages for small samples. The included evaluation prompts are proposed tests. No performance gains have been measured for this kit.
