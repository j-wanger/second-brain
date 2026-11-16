---
name: Continuous scores carried more signal than accuracy
kind: finding
attached_to:
  - {to: search-on-denser-proxy, as: evidence+}
---
Across 210 checkpoints, continuous metrics (probability mass on the answer, log-likelihood) had a much higher signal-to-noise ratio and rose more steadily over training than accuracy.

## Sources
- notes/items/arxiv-org-abs-2406-10229.md: Madaan et al., section 3.2; needs log-probabilities, which API agents do not give

## History
- 2026-11-16 b16: created from the benchmark-variance study
