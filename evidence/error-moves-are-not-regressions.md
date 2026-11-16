---
name: A move to or from ERROR is not a regression
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When diffing task results between versions, a regression is a task that gained a failure mode; a move to or from ERROR is reported as could-not-compare, never as a regression or a fix.

## Sources
- notes/items/gh-bugyal-skeptic.md: skeptic diff, decision D20

## History
- 2026-11-16 b21: created from skeptic
