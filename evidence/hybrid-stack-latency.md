---
name: A local hybrid retrieval stack costs seconds per query
aliases: [vector and rerank latency]
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence-}
---
A local vector, query-expansion and rerank stack (about 2 GB of models) cost about 16 s per warm query from the command line and about 10 s with a daemon.

## Sources
- notes/items/gh-tobi-qmd.md: qmd's own changelog (0.9.0), self-reported; a 19 s cold figure unverified

## History
- 2026-11-16 b8: created from qmd
