# AI Software Factory Template

A reusable Codex Cloud and Codex CLI repository for SaaS, EdTech, LMS, AI tutors, web apps, APIs, and business systems.

## Start or resume a project

1. Copy this repository into a new project or use it as a template when the GitHub template setting is enabled. Start on a feature branch.
2. Write a few sentences in Vietnamese or English in [RAW_IDEA.md](RAW_IDEA.md) or directly in Codex. Ask “Use Idea Builder to turn this idea into a specification” or “Dùng Idea Builder để viết đặc tả cho ý tưởng này.” Technical details are optional.
3. Review the generated IDEA.md and Vietnamese summary. Discovery defaults to INTERACTIVE, with QUICK for fewer questions and RESEARCH for a deeper feasibility and cost comparison. Explicitly approve the presented revision when it is ready.
4. After approval, Idea Builder initializes the project PLANS.md and hands off to the orchestrator for planning, implementation, testing, evaluation and delivery. Keep acceptance IDs linked to evidence and record tradeoffs in [docs/DECISIONS.md](docs/DECISIONS.md).
5. Resume on the same feature branch or restore the last checkpoint. Ask Codex to resume from IDEA_REVIEW.md during discovery or PLANS.md after handoff. Reconcile the current files with the recorded checkpoint and rerun affected gates.

See [Idea Discovery](docs/workflows/idea-discovery.md) for modes, approval and handoff, and [three synthetic examples](examples/idea-discovery/README.md) for raw ideas and complete specifications. Use `python3 scripts/validate_idea.py IDEA.md` to check specification structure and `python3 -m unittest discover -s scripts` to verify the templates, examples and workflow structure.

The [Codex skills](.agents/skills) can run sequentially in one session. The delivery workflow ends with verified evidence and a pull request for review.

Laravel/PHP with Vue or Nuxt and Node/TypeScript with React, Next.js or NestJS are supported starting points. Pick MySQL, PostgreSQL, SQLite, or Redis according to persistence and concurrency requirements. Tailwind, Bootstrap, and shadcn/ui are options when the product needs a component or styling system. Typical tests use PHPUnit, Pest, Vitest, or Playwright. Record changes in stack, including equivalent choices, in the decision log.

## Delivery profiles

| Mode | Scope | Minimum line coverage per controller and service | Extra gates |
| --- | --- | ---: | --- |
| Prototype | Validate one focused workflow with synthetic or approved data | 60% | — |
| MVP | Deliver the agreed end-to-end product slice | 80% | Rollback |
| Production-ready | Prepare an operational release candidate | 90% | Rollback and operability |

Profiles share acceptance, unit, integration, browser, coverage, responsive design, accessibility, auth, database, security, privacy, performance, and AI evaluation gates. Configure project-specific checks in a tracked copy of [the manifest template](docs/templates/gates.json). Commands run from the repository root as argument arrays. Coverage commands must enforce `FACTORY_COVERAGE_MIN` for each controller and service. Performance and AI checks must enforce project-specific budgets and accuracy thresholds. Conditional gates require a reason when inapplicable.

```bash
python3 scripts/gates.py mvp --fingerprint
python3 scripts/gates.py mvp --manifest gates.json --reviews .factory/reviews.json
```

For manual gates, copy [the review template](docs/templates/reviews.json) and save a JSON object in the ignored `.factory/reviews.json` keyed by gate ID. For each review, supply `source` from the fingerprint command, `status` set to `pass`, `reviewer` identifying the reviewer, and `evidence` describing or linking the reviewed result. Attach durable evidence in the PR or your team's evidence store. The fingerprint covers Git-tracked and unignored source files, so update evidence when the reviewed snapshot changes. Keep input manifests tracked and review changes to them like source. Run verification commands only from a checkout you trust.

The runner writes a report in `.factory/<mode>.json` and exits nonzero when a required check fails, is blocked, or the source changes mid-run. CI can run with `--automated-only`, which marks manual evidence as deferred. Run without that flag for release evidence. Keep merge and deployment subject to explicit approval.

## Reference applications

- [Laravel + Vue EdTech quiz](examples/laravel-vue) presents a synthetic math question and grades answers on the server.
- [Node.js + React pricing planner](examples/node-react) quotes a monthly seat price using a small SaaS API.

Prerequisites are Node.js 24, Python 3, PHP 8.5 with the standard Laravel and PHPUnit extensions, Composer 2, and Xdebug for coverage. Run from the repository root:

```bash
npm ci
npm ci --prefix examples/laravel-vue
npm ci --prefix examples/node-react
mkdir -p examples/laravel-vue/bootstrap/cache examples/laravel-vue/storage/framework/views examples/laravel-vue/storage/logs
composer install --working-dir=examples/laravel-vue
npx playwright install chromium
python3 -m unittest discover -s scripts
python3 scripts/gates.py prototype --manifest examples/gates.json --automated-only
```

For Codex Cloud, put the dependency-install commands in your environment setup so resumed tasks can run the same checks. For the CLI, run the same setup from your checkout. To use an existing Chromium, set `FACTORY_CHROMIUM` to its executable path. Actions runs the locked install, builds, and automated checks on pull requests. See [reference acceptance and review evidence](examples/ACCEPTANCE.md).
