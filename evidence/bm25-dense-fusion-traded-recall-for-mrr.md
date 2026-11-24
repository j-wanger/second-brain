---
name: "Fusing BM25 with dense ranks raised recall but lowered MRR"
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: mixed}
---
Equal-weight reciprocal-rank fusion (k = 60) of BM25 and dense file rankings raised Recall@20 over dense alone (0.5972 vs 0.5736) but lowered MRR (0.2144 vs 0.2425) and budgeted yield at 8k (0.3101 vs 0.3355).

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: community submission, one run per method over 345 samples; a small dense model truncating 124 of 345 queries

## History
- 2026-11-23 b177: created from Agent Retrieval Bench note item 21 (measurement lens)
