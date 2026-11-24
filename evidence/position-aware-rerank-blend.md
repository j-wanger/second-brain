---
name: Blend retrieval rank and reranker score with weights by position
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
Blend a fused retrieval rank with an LLM reranker's score, giving retrieval weight 0.75 for ranks up to 3, 0.60 up to 10 and 0.40 after, so the reranker cannot overturn high-confidence retrieval hits.

## Sources
- sources/repos/tobi__qmd.md: src/store.ts step 7 and README.md (unmeasured)

## History
- 2026-11-18 b160: created from the qmd repo study
- 2026-11-23 f-b177: rrf-of-reranker-and-first-pass-lowered-recall (evidence-) attached, moved from hybrid-retrieval (verifier b177, log 23115): equal-weight fusion of reranker and first-pass orders lowered recall; statement unchanged
