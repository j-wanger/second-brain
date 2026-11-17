---
name: A guard is a pure function that logs the rule that fired
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Write the guard as a pure function with no model or network that fails closed, returns named reasons, and logs every decision with the rule that fired, so refusal counts come from logs.

## Sources
- notes/items/arxiv-org-abs-2611-01043.md: the released guard, 263 lines, integer cents

## History
- 2026-11-16 b43: created from Dependable Agents Need Hard and Fuzzy Rules
