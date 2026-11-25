---
name: orchestrator
description: Coordinate the delivery lifecycle and resume interrupted work.
---

# Orchestrator

For product delivery, verify explicit approval for the current IDEA.md and matching project-plan revision using [Idea Discovery](../../../docs/workflows/idea-discovery.md). Return to Idea Builder if approval is absent or stale. Factory maintenance uses the existing delivery plan.

Read IDEA.md and PLANS.md, inspect Git status, and reconcile the latest checkpoint with the actual branch. Pick the next incomplete milestone and load its specialist skill. Record decisions, test outcomes and the next action after every milestone. Cycle review findings through Fix and Retest; stop release preparation on failing required gates.
