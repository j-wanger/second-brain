---
name: Sort a diff against its plan into fixed buckets
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A reviewer compares the plan file with the actual git diff and sorts findings into fixed buckets (as planned, deviations, additions not in plan, planned but not done) without judging them.

## Sources
- notes/items/gh-humanlayer-humanlayer.md: implementation-reviewer.ts against git diff main...HEAD (unmeasured)

## History
- 2026-11-16 b57: created from HumanLayer RPI
