---
name: "Allow undetermined only when a declared input is missing"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Each rule checker declares the inputs it reads from a fixed list, and may return undetermined only when a declared input is missing; a test enforces this, so withholding cannot hide a decidable case.

## Sources
- notes/items/arxiv-org-abs-2610-06193.md: registry with declared reads; unpassable rules carry their own flag

## History
- 2026-11-16 b42: created from the repository-rule compliance benchmark
