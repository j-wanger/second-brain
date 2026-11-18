---
name: A pass@K average over graded categories paid failure more than success
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one eval suite, a graded category's pass@K is 0 by construction. A row whose graded task succeeded was averaged against that 0, while a failed one was left out, so failing ranked better; ranking moved to macro avg@K.

## Sources
- sources/repos/langchain-ai__deepagents.md: libs/evals/UNIFIED_EVALS.md; observed in the suite's own cross-model ranking; no counts given

## History
- 2026-11-18 b137: created from the deepagents repo study
