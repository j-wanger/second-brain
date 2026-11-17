---
name: Dropping invalid runs reversed a review recommendation
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
---
One model produced no valid output on 17 of 82 hard tasks; counting invalid runs as failures gave it 67.1% solo, 73.2% with self-review and 75.6% with cross-review, reversing the complete-case advice to skip review.

## Sources
- notes/items/arxiv-org-abs-2607-21656.md: RESULTS.md, hard slice; the paper's complete-case analysis drops any task where any arm was invalid

## History
- 2026-11-17 b84: created from the cross-model code review paper
