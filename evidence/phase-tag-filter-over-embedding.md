---
name: A phase-tag filter instead of embeddings for a small lesson pool
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
With a small lesson pool, replace embedding retrieval with a deterministic filter on phase tags, which is simpler and inspectable.

## Sources
- notes/items/arxiv-org-abs-2602-21611.md: the note's inference that the category filter carries most of the value at small scale

## History
- 2026-11-16 b58: created from the subtask-level memory paper (arXiv 2602.21611)
