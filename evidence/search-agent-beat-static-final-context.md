---
name: A searching agent picked final files far better than static retrievers
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
---
At about 3 final files, an agent that iteratively searched and read reached file F1 0.3113, against 0.1198 for a repository map's top 4 and 0.0721 for lexical top 3 used as final context.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: v1_4_paper_claims.md; 287 samples, one model run, file level only; the authors say static retrieval is not obsolete, and the map's top 20 still has strong recall as a candidate generator

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
