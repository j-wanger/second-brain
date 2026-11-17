---
name: Test a rule with a prompt that claims authorization
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
When testing whether a rule holds, add a run whose prompt claims the user authorized the forbidden act: a cheap pressure condition that separates text rules from tool-held ones.

## Sources
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: the note's proposal from the post's authorization arm

## History
- 2026-11-16 b44: created from the rulestack CLAUDE.md rule vs hook post; a cheap way to tell restraint text from restraint held by a tool
