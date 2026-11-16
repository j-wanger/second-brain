---
name: A reranker's accuracy gain cost hundreds of times the latency
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On 1M documents, BM25 took 20 ms per query on CPU with a 0.4 GB index; the reranker that added about 11% nDCG@10 took 6,100 ms on CPU; dense models needed 3 GB and ColBERT 20 GB.

## Sources
- notes/items/arxiv-org-abs-2104-08663.md: Table 3, one dataset (DBPedia)

## History
- 2026-11-16 b10: created from BEIR
