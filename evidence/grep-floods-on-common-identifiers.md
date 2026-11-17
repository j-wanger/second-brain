---
name: Grep retrieval flooded on common identifiers until IDF reranked it
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
Plain grep retrieval failed where common identifiers such as init flooded results and overlapping context windows from different commands repeated lines; BM25 reranking, whose IDF pushes common identifiers down, recovered part of it.

## Sources
- notes/items/arxiv-org-abs-2601-23254.md: GrepRAG section 4.3 failure analysis and section 5.2

## History
- 2026-11-17 b80: created from GrepRAG
