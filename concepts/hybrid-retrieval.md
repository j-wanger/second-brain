---
name: Combine keyword, semantic and entity search
aliases: [hybrid retrieval, BM25 plus embeddings]
kind: pattern
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "finding stored items", conditions: null, evidence: "Mem0 code; no ablation reported", cost: "index per method"}
relations:
  - {to: memory-index-retrieve-read, type: supports, why: "a choice at the retrieve step"}
---
Rank stored items by several signals at once (keyword match, embedding similarity, shared entities) rather than one, since each misses what the others catch.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 search fuses semantic similarity, BM25 over lemmatised text and an entity-match boost

## History
- 2026-11-15 b1: created from Mem0
