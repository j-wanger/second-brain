---
name: "Fusing a reranker's order with the first-pass order lowered memory recall"
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence-}
---
On LongMemEval-S, equal-weight reciprocal-rank fusion (k=60) of a reranker's and the first-pass orders lowered recall_all@5 from 451 to 439 of 470 and ranking-shapes hit@1 from 91.4% to 65.7%; it was not adopted.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval-bench.md; preregistered in a sibling repo; full report external; run count not stated

## History
- 2026-11-23 b177: created from gbrain note item 31 (measurement lens)
