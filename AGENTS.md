# Repository instructions

For new product ideas and changes to approved product scope, start with RAW_IDEA.md and the [idea-builder skill](.agents/skills/idea-builder/SKILL.md). Follow [Idea Discovery](docs/workflows/idea-discovery.md) and resume from IDEA_REVIEW.md. Require explicit user approval for the current IDEA.md revision before project planning or product implementation. After approval, initialize project-specific PLANS.md and hand off to the orchestrator.

For factory maintenance and approved delivery, read IDEA.md, PLANS.md, the selected delivery profile, and the orchestrator skill. Resume the active milestone from the recorded checkpoint. Use the skills under .agents/skills as runbooks, invoking each role in sequence in the current session when delegation is unavailable.

Follow Idea → Research → Requirements → Architecture → UI/UX → Planning → Implementation → Testing → Review → Fix → Retest → Release. For APIs and other projects without a UI, review the consumer experience and record the reason for any inapplicable browser requirements.

Map acceptance IDs to tests and gate evidence. Keep work on a feature branch and commit coherent milestones with updated PLANS.md. Record consequential decisions in docs/DECISIONS.md. Preserve unrelated changes, use synthetic data, and keep secrets out of source, checkpoints, and logs. Never deploy or merge into main without explicit approval.

Run the selected profile's gates. Record the commands and outcomes, including failed or blocked checks. Reopen affected gates after fixes. Hand off with the tested revision, evidence, open risks, rollback instructions, and PR.
