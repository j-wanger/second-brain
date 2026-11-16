---
name: Check a cheap eval by how often it orders pairs as the target does
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Decision accuracy is the share of system pairs whose order on the cheap setting matches their order on the target setting; use it to check whether a cheap split predicts the decision.

## Sources
- notes/items/arxiv-org-abs-2508-13144.md: section 2.1, equation 1, a scaled Kendall's tau

## History
- 2026-11-16 b16: created from Signal and Noise
