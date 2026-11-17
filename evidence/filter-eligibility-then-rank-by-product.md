---
name: Filter eligible memories first, then rank by relevance times weight times recency
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
  - {to: memory-fit-for-use, as: technique}
---
Filter memories by eligibility (active, in scope, valid at a date) before ranking, then score BM25 relevance times weight times recency (180-day half-life, 0.25 floor), optionally fused with a vector index by RRF (k=60).

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: core/recall.py; no ablation of the constants is shown

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
