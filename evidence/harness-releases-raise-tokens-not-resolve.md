---
name: Harness releases raised tokens while resolve rate stayed flat
aliases: [harness token creep]
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Across 35 releases of one harness with the model fixed, resolve rate ranged 23-39% with no significant trend (rho 0.208, p 0.231), while tokens per task rose over 70%, about 391K to 668K (rho 0.743).

## Sources
- notes/items/arxiv-org-abs-2607-03691.md: RQ1; one harness and one model; 50 SWE-bench Verified tasks, two runs each

## History
- 2026-11-16 b10: created from the harness-evolution study
