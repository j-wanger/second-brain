---
name: Index-free grep retrieval beat indexed retrieval for code completion
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On CrossCodeEval Python with DeepSeek-V3.2, exact match was 15.6 with no retrieval, 25.0 with BM25, 36.6 with RLCoder, 38.6 with naive grep and 42.3 with grep plus rerank and merge; next-line completion on benchmarks the backbones may have seen.

## Sources
- notes/items/arxiv-org-abs-2601-23254.md: GrepRAG Table 5; the authors admit possible training contamination; a fixed 4,096-token budget, not agentic editing
- sources/repos/ZJU-ACES-ISE__greprag.md: README reports 7.04-15.58% relative exact-match gain over the best baseline on CrossCodeEval; models, baselines and runs not given there

## History
- 2026-11-17 b80: created from GrepRAG
- 2026-11-17 f-b80: moved from deterministic-baseline-first to cost-beside-accuracy (verifier b80, log 12243): a model writes the grep queries and deterministic BM25 scored lowest; the finding is a simple baseline beating heavier methods
- 2026-11-17 b109: Sources line from the GrepRAG repo study
