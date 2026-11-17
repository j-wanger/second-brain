---
name: A reference-conditioned model verifier matched test execution as a training signal
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence-}
---
In place of tests run in per-repository containers, a model verifier given the reference patch matched execution for training a coding agent: filtered fine-tuning 60.6 vs 60.0, RL 62.0 vs 62.4. Unfiltered data (58.8) fell below the base model (59.6).

## Sources
- notes/items/arxiv-org-abs-2606-28436.md: Dockerless, Tables 1 and 3; the verifier needs a golden patch, and building containers was the cost avoided

## History
- 2026-11-17 b72: created from Dockerless
