---
name: Indexing raw observations as one more stream raised recall
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
  - {to: hybrid-retrieval, as: evidence+}
---
Adding raw observation text as one more fused ranking stream raised LongMemEval-S hit@5 from 0.662 to 0.951 with keyword search and from 0.796 to 0.936 with local embeddings, at 3.8% and 17% more top-five context tokens.

## Sources
- sources/repos/akitaonrails__ai-memory.md: one run per arm on 470 questions; a re-run gave local 0.945

## History
- 2026-11-17 b111: created from the ai-memory repo study
