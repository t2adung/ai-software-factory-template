# Idea Discovery

RAW_IDEA.md → Idea Discovery → Clarification → Research → Draft IDEA.md → User Approval → Project Planning → Autonomous Development → Testing → Evaluation → Delivery

Use this workflow for new products and changes to approved product scope. Factory template maintenance follows the repository's existing delivery instructions. The Idea Builder prepares the specification. The orchestrator owns delivery after approval.

## Intake and discovery modes

Take a few sentences in Vietnamese or English from RAW_IDEA.md or chat. Save chat intake in RAW_IDEA.md. If both describe different active ideas, resolve which one the user intends before overwriting either. Use INTERACTIVE when the user has no mode preference.

| Mode | Behavior |
| --- | --- |
| QUICK | Draft using documented, reversible assumptions. Ask only when an unresolved issue prevents a coherent or responsible draft. |
| INTERACTIVE | Ask essential questions before finalizing the specification. Draft directly when the intake answers those questions. |
| RESEARCH | Investigate existing solutions, alternatives, feasibility and cost. Cite dated sources, state uncertainties and ask remaining essential questions. |

Ask in the user's language, focusing on user goals or choices they can make. Record confirmed answers and mark inferred business requirements as assumptions. For simple projects, choose the smallest viable approach and document a technical default. All modes can use targeted research when feasibility is uncertain. Use public documentation and synthetic examples. Keep unapproved external spending at zero, including paid trials, provisioned resources and metered API calls. Estimates and product approval do not authorize spending.

## Draft and review

Create IDEA.md from [the specification template](../templates/idea-template.md). Use concrete contracts and measurable pass conditions. Cover applicable SaaS, EdTech, LMS, AI, web, API or business concerns, including student data and AI evaluation where relevant. List blocking decisions plainly. A draft may expose blockers, but approval and handoff require their resolution.

Copy [the review template](../templates/idea-review.md) to root-level IDEA_REVIEW.md. Before requesting approval, run `python3 scripts/validate_idea.py IDEA.md`. Record the exact draft identity using `git hash-object --no-filters IDEA.md`. Present the revision identifier and a short Vietnamese summary covering the outcome, MVP, exclusions, major assumptions and costs. Ask for an explicit decision in the user's language, such as “Tôi duyệt bản IDEA.md này” or “I approve this IDEA.md revision.”

## Approval gate and handoff

Pause product planning and implementation until the user explicitly approves the presented revision. A request for changes, silence, a structural validation pass or a general instruction to continue supplies no approval. Record the approver, date, evidence and approved blob in IDEA_REVIEW.md. Recompute the IDEA.md blob and require it to match both the presented and approved blobs before proceeding. Any draft edit reopens review.

Once approved, initialize project-specific PLANS.md from the approved IDEA.md. Record the approved blob and review path, delivery profile, milestones, mapped requirement and acceptance IDs, verification commands or planned checks, and the next action. Preserve existing work and history. If resuming, update the existing project plan instead of initializing it again. Invoke the orchestrator with the recorded checkpoint. Follow the existing profile gates, review, retest and PR process.

## Checkpoint and resume

Update IDEA_REVIEW.md before waiting for clarification or approval and after each discovery phase. Use stages such as intake, clarification, research, draft, awaiting approval, approved and handed off. Record the active mode, language, raw idea blob (`git hash-object --no-filters RAW_IDEA.md`), draft blob if present, decisions, evidence, blockers and one next action. Save those files in a durable feature-branch checkpoint with any draft. Keep sensitive material out of tracked files.

On resume, inspect Git status and load RAW_IDEA.md, IDEA_REVIEW.md, IDEA.md and any project PLANS.md. Compare recorded raw and draft blobs with current files. If either changed or conflicts with the checkpoint, reconcile scope and reopen review before further delivery. Keep approval evidence in IDEA_REVIEW.md and implementation progress in PLANS.md. If approval is missing, stale or unverifiable, return to discovery or review.
