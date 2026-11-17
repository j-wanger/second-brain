---
name: A third of correct repair patches matched the developer fix exactly
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
In a repair study on Defects4J, 36% of the correct patches were identical to the developer fix, a sign of training data leakage.

## Sources
- notes/items/arxiv-org-abs-2304-00385.md: noted as a leakage caveat

## History
- 2026-11-16 b49: created from ChatRepair
