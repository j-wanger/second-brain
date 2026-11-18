---
name: Random context added little; oracle context showed large headroom
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
With tools and budgets fixed and only the starting context varied, random non-gold files added 0.02 File F1, retrieval seeds about 0.075 with fewer reads, and oracle gold files 0.31.

## Sources
- notes/items/arxiv-org-abs-2607-24882.md: Tables 16-17; one run per cell, descriptive only by the authors' account
- sources/repos/eyuansu62__agent-retrieval-bench.md: 45-sample pilot, File F1 0.3222 unseeded, 0.3437 random, 0.3967 fused retrieval, 0.6337 oracle; fused seeds worsened 33.3% of samples and improved 42.2%

## History
- 2026-11-16 b30: created from Agent Retrieval Bench
- 2026-11-17 b124: Sources line from the Agent Retrieval Bench repo study
