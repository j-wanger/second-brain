---
name: "Adding code-graph neighbours to BM25 lowered recall"
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence-}
---
Adding compiler-resolved code-graph neighbours to BM25 lowered Recall@20 by 0.047 (95% interval −0.085 to −0.007) on 290 samples; MRR and budgeted yield showed no gain.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: community submission, one run; graph built for 190 of 218 snapshots; the Go graph omits test files; indexing cost 22,541 s

## History
- 2026-11-23 b177: created from Agent Retrieval Bench note item 20 (measurement lens)
