---
name: A bandit picks the proposer model each generation
status: dropped
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
A UCB1 bandit picks the proposer model for each generation, rewarded by exp(max(child - baseline, 0)) - 1, where the baseline is the better of the parent and the initial program: scale-free, and only improvements count.

## Sources
- notes/items/arxiv-org-abs-2509-19349.md: ShinkaEvolve AsymmetricUCB, paper 3.3

## History
- 2026-11-16 b16: created from ShinkaEvolve
- 2026-11-16 f-b16: dropped (verifier b16: choosing which proposer model to call does not carry out search-from-an-archive's statement; no idea in the store covers choosing among proposer models)
