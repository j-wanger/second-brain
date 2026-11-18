---
name: "Score each check by its pass-rate gap"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: deterministic-baseline-first, as: technique}
---
Score each check by its gap, P(pass | correct) minus P(pass | incorrect), counted on an oracle-labelled calibration set and smoothed with Beta(1,1). A check with near-zero gap adds only cost; drop or demote it.

## Sources
- notes/items/arxiv-org-abs-2606-24453.md: the paper's critic likelihoods; a belief update weights critics by this gap automatically
- notes/items/arxiv-org-abs-2606-24453.md: likelihoods as counts on an oracle-labelled calibration set with one pseudo-pass and one pseudo-fail; fix and break rates from consecutive refinement pairs
- notes/items/arxiv-org-abs-2606-24453.md: proposed: log each checker's verdict beside later ground truth, compute both pass rates, drop near-zero-gap checkers (unmeasured)

## History
- 2026-11-16 b42: created from the Bayesian check-orchestration paper
- 2026-11-16 b42: estimation detail from the same source added
- 2026-11-16 b42: the note's logging proposal added
