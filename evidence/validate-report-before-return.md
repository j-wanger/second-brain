---
name: Validate the agent's report in code before it returns
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Run a deterministic validator over the agent's report (fields, sort order, links), with its own tests, and require the agent to fix every validation error before it returns.

## Sources
- notes/items/gh-zhen-bo-smell-check.md: scripts/validate_report.py (unmeasured)
- notes/items/gh-disler-claude-code-hooks-mastery.md: a Stop hook checks the newest spec file holds each required heading and on a miss says what to add and not to stop

## History
- 2026-11-16 b57: created from smell-check
- 2026-11-17 b73: Sources line from the hooks-mastery repo study
