---
name: Memory systems spent hours and millions of tokens to ingest where raw retrieval took minutes
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Three memory additions spent 21.6-109.3M model tokens and 2.9-8.8 hours to ingest a benchmark, against 12 minutes for plain retrieval over raw history, which matched or beat them on accuracy.

## Sources
- notes/items/arxiv-org-abs-2610-30755.md: section RQ3; conversation QA benchmarks

## History
- 2026-11-16 b64: created from the RAW-RAG paper
