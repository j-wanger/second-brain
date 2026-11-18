---
name: A grader mutation operator declines when it cannot prove its mutant
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Each operator that mutates a passing output declines when it cannot prove the mutant is wrong, or still right, for that case, so the report never accuses a check falsely.

## Sources
- notes/items/gh-egnaro9-evalmut.md: evalmut/operator.py and operators.py, 25 operators; one author, 4 stars
- sources/repos/egnaro9__evalmut.md: the paper frames it as giving up mutant complexity for provability; a hole is inferred only from an output proven wrong that the grader passed

## History
- 2026-11-16 b27: created from evalmut
- 2026-11-17 b122: Sources line from the evalmut repo note
