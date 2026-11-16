---
name: Defer the done check during background work, with capped check-ins
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Skip completion evaluation while background work runs; after 30 minutes of waiting, run a check-in turn, doubling the interval to 1 h then 2 h, with at most three idle check-ins between user prompts.

## Sources
- notes/items/code-claude-com-docs-en-goal.md: /goal docs; unmeasured

## History
- 2026-11-16 b34: created from the /goal docs
