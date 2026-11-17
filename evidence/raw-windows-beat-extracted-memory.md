---
name: Raw history windows beat extracted facts, summaries and graph links
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
On MemoryAgentBench with one small reader model, retrieval over raw history windows scored 48.32, against 28.70 for model-extracted atomic facts, 42.51 for summaries and 42.54 for graph links.

## Sources
- notes/items/gh-litmeb-raw-rag.md: paper ablation as given in the README, not reproduced; conversation QA only; the paper reads the loss as relations and dependency paths
- notes/items/arxiv-org-abs-2610-30755.md: atomic-fact extraction cost 19.6 points because it broke few-shot example structure (test-time learning 47.7% to 15.4%); summaries and graph expansion about 5.8 each
- sources/repos/Litmeb__RAW-RAG.md: README ablation, single reader GPT-4o-mini, no seeds stated

## History
- 2026-11-16 b60: created from the RAW-RAG repo study
- 2026-11-16 b64: Sources line from the RAW-RAG paper note
- 2026-11-17 b98: Sources line from a second RAW-RAG repo study
