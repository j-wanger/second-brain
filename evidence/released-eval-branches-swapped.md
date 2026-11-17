---
name: A released eval script ran the retrieval branches swapped
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Read in code, a selective-retrieval paper's released eval script generates without context when retrieval is chosen and with it otherwise; a pull request reporting this was closed unmerged.

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: eval_vllm_repoformer.py lines 87-90; whether the paper's numbers came from this script is unverified

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
