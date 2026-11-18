---
name: "Which way of checking won depended on verifier cost and the prior"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Over 7,020 sweep points: with verifier cost at or above the reward, belief-tracking control won; with moderate cost and a near-oracle public-test critic, a single gate tied or won; with cheap verification or a high prior, verifying everything won.

## Sources
- notes/items/arxiv-org-abs-2606-24453.md: main grid appears to be replay over pre-sampled 3-patch pools, not live runs (inferred); Python only

## History
- 2026-11-16 b42: created from the Bayesian check-orchestration paper
