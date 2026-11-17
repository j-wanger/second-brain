---
name: A new model unlike past ones slowed every prediction-guided evaluator
kind: finding
attached_to:
  - {to: adaptive-eval-gain-is-early, as: evidence-}
---
When a new model differed from the past models whose results guided item selection, every sequential evaluator needed more queries to reach the target band width.

## Sources
- notes/items/arxiv-org-abs-2607-17409.md: section 6, synthetic data only

## History
- 2026-11-17 b76: created from the anytime-valid LLM evaluation paper
