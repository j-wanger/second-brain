---
name: A 30-task subset matched the full context suite's scores for two models
kind: finding
attached_to:
  - {to: subset-stratified-by-past-outcome, as: evidence+}
---
A 30-task subset of a 100-task context benchmark, calibrated on the same two models' full-suite runs, scored 85.0% and 92.2% where the full suite gave 85.0% and 92.0%, so the match is in-sample. It preserves the aggregate, not cross-model order.

## Sources
- sources/repos/langchain-ai__deepagents.md: libs/evals/UNIFIED_EVALS.md; Terra 510/600 vs 153/180, Luna 552/600 vs 166/180; six rollouts, bare harness, two models; authors warn against using it to overstate a model-pair gap

## History
- 2026-11-18 b137: created from the deepagents repo study
- 2026-11-18 f-b137: statement reworded (verifier b137, log 18752): the subset was calibrated on the same two models, so the match is in-sample
