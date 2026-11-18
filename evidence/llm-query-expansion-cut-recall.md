---
name: Model query expansion cut memory recall; a reranker added a little
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On 470 LongMemEval-S questions, hybrid search had strict recall_all@5 of 93.40% without a reranker and 95.53% with one; adding model multi-query expansion dropped it to 54.26%, and autocut 0.35 to 80.64%.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval-bench.md; single run, retrieval only, k=5

## History
- 2026-11-17 b126: created from the gbrain repo study
