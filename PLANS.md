# Active delivery plan

## Template baseline

- Mode: prototype
- Phase: release preparation
- Objective: reusable Codex Cloud and CLI workflow with two runnable references.
- Acceptance: discover all roles, recover from committed state, enforce delivery gates, and verify both references.
- Next action: review the reference gate report and CI on the pull request.

| Milestone | Evidence | State |
| --- | --- | --- |
| Workflow and roles | AGENTS.md, 13 skill runbooks, decision log and templates | Implemented |
| Gate runner | Mode manifests, runner tests and CI | Implemented |
| Reference applications | QUIZ-01, QUIZ-02, PRICE-01, PRICE-02, UX-01 and PERF-01 in examples/ACCEPTANCE.md | Implemented |
| Release preparation | Prototype verification against the tested snapshot and pull request review | In progress |

## Checkpoint format

For each milestone, record phase, acceptance IDs, files touched, decisions, commands and outcomes, unresolved issues, and one concrete next action. Commit the checkpoint with the work it describes. Record an exact tested revision in the PR or verification log once it exists.
