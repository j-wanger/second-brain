---
name: Rerank one best chunk per document, not the whole body
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
Before reranking, split each candidate document into chunks and send only the chunk with most keyword overlap, since reranking cost grows with tokens; intent terms count 0.5 against query terms in picking the chunk.

## Sources
- sources/repos/tobi__qmd.md: src/store.ts step 5; falls back to the first chunk (unmeasured)

## History
- 2026-11-18 b160: created from the qmd repo study
