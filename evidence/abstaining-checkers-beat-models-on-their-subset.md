---
name: Abstaining code checkers were right where they answered, above the best models
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
An abstaining AST counter matched 15 of 16 references and abstained on one; an import resolver answered 40 of 120 eligible cases, all correct, where the best models scored 43-57% on that same subset.

## Sources
- notes/items/arxiv-org-abs-2610-33389.md: Table VI; references are mostly unreviewed synthetic labels

## History
- 2026-11-16 b34: created from OneCodeReviewBench
