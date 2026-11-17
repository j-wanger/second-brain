---
name: One never-reset repair counter across every feedback source
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Keep one repair-round counter for review findings, CI follow-ups and human change requests together; nothing resets it, and at 3 the task blocks for a person.

## Sources
- notes/items/gh-owainlewis-machinist.md: repair() RepairRound; read in code, cap chosen, not measured

## History
- 2026-11-16 b66: created from Machinist
