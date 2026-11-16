---
name: Per-difficulty strategy matched best-of-N at a quarter of the compute
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Choosing the strategy per difficulty bin matched best-of-N with about 4x less compute. At matched FLOPs, a small model with extra inference beat a 14x larger model on easy and medium questions, but not on the hardest.

## Sources
- notes/items/arxiv-org-abs-2408-03314.md: Snell et al.; depends on fine-tuned models, checkable answers, oracle difficulty bins and a cross-validated strategy pick; MATH only

## History
- 2026-11-16 b16: created from Snell et al. on test-time compute
