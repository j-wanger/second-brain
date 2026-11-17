---
name: A written agent rule with an unwired guard drifted far from its target
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
An agent-built repository's rules file said never create new test files and targeted exactly 2; the head had 38, with 36 moves pending, and the guard script existed but none of the nine workflows called it.

## Sources
- notes/items/cursor-com-blog-scaling-agents.md: one repository, verified by the note author through the API

## History
- 2026-11-16 b43: created from Cursor's scaling-agents post and its output repository
