---
name: Raw history windows beat extracted facts, summaries and graph links
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
On MemoryAgentBench with one small reader model, retrieval over raw history windows scored 48.32, against 28.70 for model-extracted atomic facts, 42.51 for summaries and 42.54 for graph links.

## Sources
- notes/items/gh-litmeb-raw-rag.md: paper ablation as given in the README, not reproduced; conversation QA only; the paper reads the loss as relations and dependency paths

## History
- 2026-11-16 b60: created from the RAW-RAG repo study
