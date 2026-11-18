---
name: A 30-task subset matched the full context suite's scores for two models
kind: finding
attached_to:
  - {to: anchor-subset-predicts-full-eval, as: evidence+}
---
A 30-task subset of a 100-task context benchmark, stratified by source difficulty, scored 85.0% and 92.2% where the full suite gave 85.0% and 92.0% for two models. It preserves the aggregate, not cross-model order.

## Sources
- sources/repos/langchain-ai__deepagents.md: libs/evals/UNIFIED_EVALS.md; Terra 510/600 vs 153/180, Luna 552/600 vs 166/180; six rollouts, bare harness, two models; authors warn against using it to overstate a model-pair gap

## History
- 2026-11-18 b137: created from the deepagents repo study
