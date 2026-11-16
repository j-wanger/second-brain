---
name: Optimizing cost with accuracy cut cost at equal accuracy
aliases: [multi-objective prompt search]
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A search over few-shot examples and formatting on both cost and accuracy kept accuracy about equal to accuracy-only search and cut variable cost 53% and 41% on two models; the search paid for itself after about 1,300 tasks.

## Sources
- notes/items/arxiv-org-abs-2407-01502.md: Section 3, one QA benchmark with 100 training and 200 evaluation samples

## History
- 2026-11-16 b9: created from AI Agents That Matter
