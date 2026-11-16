---
name: Propose new factors from pairs the current factors misorder
kind: technique
attached_to:
  - {to: search-memory-as-tested-factors, as: technique}
---
Fit a pairwise ranker on factor-label differences, pick pairs with a large score gap that it misorders, and give only those pairs to the model proposing new factors.

## Sources
- notes/items/arxiv-org-abs-2610-29303.md: ExpEvolve Alg. 2, App. H.2 (ridge pairwise ranker)

## History
- 2026-11-16 b19: created from ExpEvolve
