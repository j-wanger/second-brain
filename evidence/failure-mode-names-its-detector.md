---
name: For each failure mode, the reviewer names what detects it
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Ask the reviewer, per failure mode, for what, where, the trigger, which test or signal detects it (or nothing), and whether the change covers it.

## Sources
- notes/items/gh-the-pr-agent-pr-agent.md: optional FailureMode block in pr_reviewer_prompts.toml (detected_by, covered_in_this_pr); unmeasured

## History
- 2026-11-16 b54: created from PR-Agent
- 2026-11-16 m-b51: pair-guides-with-sensors attachment moved to enforce-advice-at-action-points (the idea was dropped in f-b48 as a rival of enforce-advice-at-action-points; the b54 lane attached it after the drop)
