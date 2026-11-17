---
name: Freeze full chunks and re-embed only the open tail on each message
kind: technique
attached_to:
  - {to: incremental-index-work-bounded-by-new-content, as: technique}
---
Indexing raw history as it arrives, keep full-size chunks immutable and re-embed only the last partial chunk plus new ones, so each step's work depends on new content and the overlap tail, not the whole prefix.

## Sources
- sources/repos/Litmeb__RAW-RAG.md: rag_adapter.py, used in the sequential latency experiments; unmeasured on its own

## History
- 2026-11-17 b98: created from the RAW-RAG repo study
- 2026-11-17 f-b98: verifier b98 (log 14205): moved from raw-value-summary-key, which it does not carry out, to the new idea incremental-index-work-bounded-by-new-content
