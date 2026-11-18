---
name: Self-edited context beat summaries on deep research, tied on coding
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
  - {to: learn-the-context-policy, as: evidence-}
---
Self-edited context scored 59.4% on a deep-research benchmark, 11.4% relative over summary compaction with 21.5% fewer FLOPs at a 32K cap; on a terminal coding benchmark accuracy only tied, at 70% of the FLOPs.

## Sources
- notes/items/arxiv-org-abs-2609-37725.md: Section 5, Qwen3.6-27B; zero-shot results without confidence intervals; EdgeBench 44.6 vs 42.3 is best of three seeds
- sources/repos/facebookresearch__context-language-models.md: README restates 11.4% higher accuracy with 21.5% fewer FLOPs on BrowseComp-Plus; baselines, models and seeds not stated in the repo

## History
- 2026-11-16 b30: created from Context Language Models
- 2026-11-17 b125: Sources line added from the Context Language Models repo study
