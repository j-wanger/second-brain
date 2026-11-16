---
name: A cheap embedding filter did most of the work; a model judge added little
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
In an evolutionary code search, an embedding-similarity novelty filter gave substantial gains, and a model novelty judge on top of it added only a marginal gain.

## Sources
- notes/items/arxiv-org-abs-2509-19349.md: ShinkaEvolve section 5; circle packing only, qualitative, no seeds or variance in the text

## History
- 2026-11-16 b16: created from ShinkaEvolve
