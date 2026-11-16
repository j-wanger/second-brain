---
name: "A rule checker selects the situation, not the violation"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A rule checker's precondition selects the situation (every push), never the violation, so compliant cases are counted; it returns Satisfied, Violated or Undetermined, never pass or fail, and ships satisfied, violated and no-target cases.

## Sources
- notes/items/arxiv-org-abs-2610-06193.md: checker-authoring guide

## History
- 2026-11-16 b42: created from the repository-rule compliance benchmark
