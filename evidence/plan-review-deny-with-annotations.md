---
name: Deny the plan step with the reviewer's annotations as the reason
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A hook on the agent's exit-plan step opens the plan for review; with annotations it denies with them as the reason, so the agent must revise. A revised plan points to the last version so review shows a diff.

## Sources
- notes/items/gh-umputun-revdiff.md: revdiff plugins/revdiff-planning plan-review-hook.py (PreToolUse on ExitPlanMode)

## History
- 2026-11-17 b75: created from revdiff
