---
name: Commit bug-risk ranking got most of its gain from size alone
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Ranking commits by a git-feature risk model caught 64.6% of bug-inducing commits in the top 20%, against 49.5% biggest-diff-first and 19.6% random; size alone gave two thirds of the gain, and extra features, tuning and graph embeddings changed nothing.

## Sources
- notes/items/arxiv-org-abs-2611-06950.md: 20 Java projects (49-64% on 155 projects in 11 languages); SZZ labels; an upper bound that assumes heavy work catches the bug; static AST detectors were no better than method length

## History
- 2026-11-17 b82: created from the KG-AST budgeted CI and review paper (arXiv 2611.06950)
