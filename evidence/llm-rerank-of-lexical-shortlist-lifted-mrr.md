---
name: "An LLM reranker over a lexical shortlist lifted code-retrieval MRR"
kind: finding
attached_to:
  - {to: retrieve-wide-then-rerank-top-k, as: evidence+}
---
A ripgrep and BM25 shortlist reranked per chunk by a paid LLM reached Recall@20 0.7019 and MRR 0.4043 on 345 samples, against 0.636 and 0.216 for a repository map, at about $0.62 per run.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: community submission by the tool's maintainer, mean of three runs; the repository-map run predates a determinism fix and is not comparable with later reruns; 60 queries truncated

## History
- 2026-11-23 b177: created from Agent Retrieval Bench note item 19 (measurement lens)
