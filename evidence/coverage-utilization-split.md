---
name: Split accuracy into coverage and utilization
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Split a memory system's accuracy into coverage (was sufficient evidence retrieved) and utilization (accuracy given sufficient evidence), to tell whether to fix retrieval or the reader.

## Sources
- notes/items/arxiv-org-abs-2610-30755.md: section 5; the note maps it onto planted bugs: was the needed fact in context, and was it acted on
- sources/repos/TaoZhen1110__MemConflict.md: diagnose_failures.py labels each failed answer a retrieval failure (gold memory not in top 3) or a utilization failure, and reports Hit@3 minus answer accuracy as the gap

## History
- 2026-11-16 b64: created from the RAW-RAG paper
- 2026-11-17 b106: Sources line from the MemConflict repo; statement unchanged
