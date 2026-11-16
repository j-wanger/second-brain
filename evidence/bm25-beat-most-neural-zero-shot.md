---
name: Plain BM25 beat most neural retrievers out of domain
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Zero-shot over 18 datasets (nDCG@10), BM25 beat 7 of 9 neural methods on average (DPR -47.7%, ANCE -7.4%, TAS-B -2.8%); BM25 plus a cross-encoder reranker gained +11% and beat BM25 on 16 of 18.

## Sources
- notes/items/arxiv-org-abs-2104-08663.md: Table 2; 2021 models; later dense models reportedly beat BM25's average (unverified); part of BM25's lead comes from label bias (see pooled-labels-favour-lexical)

## History
- 2026-11-16 b10: created from BEIR
