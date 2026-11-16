---
name: "Tag each rule by the evidence that decides it"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Tag each rule by what decides it: end state, base-versus-head diff, command log, or judgment. Keep a rule for code only if the file the check opens and its failure condition can be named without 'reasonably'.

## Sources
- notes/items/arxiv-org-abs-2610-06193.md: rubric for 823 checkable rules

## History
- 2026-11-16 b42: created from the repository-rule compliance benchmark
