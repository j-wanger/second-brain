---
name: "The best code retriever overall ranked last-tier on one task family"
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
  - {to: no-weighted-composite-score, as: evidence+}
---
On 287 code-retrieval samples, an embedding model led overall MRR (0.2296) but scored 0.0827 on trace-to-code, where a structural repository map led (0.2742) and lexical search came second (0.2075).

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: reviewed leaderboard; single-shot file ranking, one run per model; 101 trace-to-code samples

## History
- 2026-11-23 b177: created from Agent Retrieval Bench note item 13 (measurement lens)
