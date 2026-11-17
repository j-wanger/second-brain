---
name: Ability estimate gave the validity gain, adaptive selection the variance cut
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Ablating an adaptive IRT benchmark method split its credit: the ability estimate gave most of the validity gain, adaptive selection most of the variance cut, and IRT on random items sometimes had more variance than plain accuracy.

## Sources
- notes/items/arxiv-org-abs-2509-11106.md: Fluid Benchmarking, section 5 ablation
- notes/items/gh-allenai-fluid-benchmarking.md: the repo restates the split from the abstract: latent ability improves validity, adaptive item choice reduces variance, on MMLU with fifty times fewer items; experiments replay precomputed responses

## History
- 2026-11-17 b79: created from Fluid Benchmarking
- 2026-11-17 b79: Sources line from the fluid-benchmarking repo
