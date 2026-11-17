---
name: For each failure mode, the reviewer names what detects it
kind: technique
attached_to:
  - {to: pair-guides-with-sensors, as: technique}
---
Ask the reviewer, per failure mode, for what, where, the trigger, which test or signal detects it (or nothing), and whether the change covers it.

## Sources
- notes/items/gh-the-pr-agent-pr-agent.md: optional FailureMode block in pr_reviewer_prompts.toml (detected_by, covered_in_this_pr); unmeasured

## History
- 2026-11-16 b54: created from PR-Agent
