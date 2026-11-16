---
name: Audit items with three per-item counts instead of a fitted model
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Per item, compute over archived runs the pass or catch rate, the rate a fixed trivial baseline achieves, and the point-biserial correlation with each examinee's total. Never caught suggests a dead item; caught by the baseline adds no signal.

## Sources
- notes/items/arxiv-org-abs-2505-15055.md: the note's deterministic adaptation of PSN-IRT, inferred and untested; rates are noise below about 20 runs

## History
- 2026-11-16 b26: created from PSN-IRT
