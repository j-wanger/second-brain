---
name: Expand retrieved windows back to whole units before reading
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Show retrieved windows expanded back to whole units, such as whole turns, label each with its retrieval and rerank scores, and optionally sort them by time when state changes matter.

## Sources
- notes/items/gh-litmeb-raw-rag.md: _format_context in rag_adapter.py; unmeasured
- notes/items/arxiv-org-abs-2610-30755.md: rag_adapter.py expands 256-token windows back to whole message turns after a cross-encoder rerank to the top 15, and drops chunks dated after the question

## History
- 2026-11-16 b60: created from the RAW-RAG repo study
- 2026-11-16 b64: Sources line from the RAW-RAG paper note
