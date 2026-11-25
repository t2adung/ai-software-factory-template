# Decision log

| ID | Decision | Rationale | Tradeoff |
| --- | --- | --- | --- |
| ADR-001 | Use a Python standard-library gate runner | Runs in CLI, Cloud, and Actions without another package install | Projects supply stack-specific commands |
| ADR-002 | Use committed Markdown for checkpoints | Plans and decisions travel with the code and survive sessions | Agents update the checkpoint at milestone boundaries |
| ADR-003 | Keep reference apps small and use synthetic fixtures | Exercises full request and browser flows without accounts or external services | Product teams supply persistence, identity, and operational controls as needed |
| ADR-004 | Use Node's built-in test and coverage runner | Enforces a separate threshold for each target file without a coverage dependency | Coverage flags require the documented Node version |
