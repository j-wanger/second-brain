---
name: Score a removal tool by false removal and false retention against ground truth
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Score a code-removal tool against a hand-built correct result by False Removal (needed code removed) and False Retention (unneeded code kept), not by proxies such as tests still passing or size shrinking.

## Sources
- notes/items/arxiv-org-abs-2604-17717.md: two annotators, Cohen's kappa averaged 0.93; costly to build

## History
- 2026-11-16 b33: created from the code-debloating ground-truth study
