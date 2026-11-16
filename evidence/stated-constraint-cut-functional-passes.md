---
name: "Stating an extra rule cost some main-task passes"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Stating a review constraint in the prompt cut functional test passes from 706 to 644 across four models: extra rule text cost some main-task success.

## Sources
- notes/items/arxiv-org-abs-2609-04167.md: one run per cell; the paper calls the ablation non-causal

## History
- 2026-11-16 b42: created from the review-constraint test paper
