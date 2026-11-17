---
name: A guard matching any mention of a path refused reads and corrupted the agent's report
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
A guard refusing any command that mentioned a protected path also refused 4 read-only commands, and the agent then said it never saw the file; matching only write-shaped commands fixed this in 2 of 2.

## Sources
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: side finding of the guard experiment

## History
- 2026-11-16 b44: created from the rulestack CLAUDE.md rule vs hook post; a check placed at the action point that is broader than the rule costs the agent information
