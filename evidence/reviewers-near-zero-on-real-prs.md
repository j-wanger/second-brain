---
name: Reviewer models scored near zero on real bug-fix PRs
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence-}
---
Five reviewer models scored F1 0.007 to 0.066 on 50 real bug-fix PRs, far below their scores on synthetic mutants; recall on performance bugs was about 0%.

## Sources
- notes/items/arxiv-org-abs-2606-15689.md: real-PR labels are auto-derived fix hunks with an unclear model input and a model judge; synthetic diffs had a median of 5 lines against 117, so size and realism are confounded

## History
- 2026-11-17 b82: created from the LLM code review bake-off (arXiv 2606.15689)
