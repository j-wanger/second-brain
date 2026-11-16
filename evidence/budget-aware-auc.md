---
name: Score a search by area under best-so-far against cost
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Score a search run by the area under its best-so-far score curve, with cumulative model cost on the x axis up to budget B; a run that stops early holds its last score, and overspend is cut at B.

## Sources
- notes/items/arxiv-org-abs-2610-03675.md: budget_aware_auc, about 40 deterministic lines

## History
- 2026-11-16 b18: created from FrugalEvo
