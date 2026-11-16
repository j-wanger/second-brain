---
name: Control a rewrite step with the same writer on full input
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When answers are rewritten from a cut input, add a control where the same writer regenerates from the full input; if it reproduces source accuracy, any drop belongs to the cut, not the rewrite.

## Sources
- notes/items/arxiv-org-abs-2610-36952.md: Section 4.3; the full-trace control reproduced source accuracy within 0.6 points

## History
- 2026-11-16 b10: created from the reasoning-cost study
