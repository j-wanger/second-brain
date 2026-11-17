---
name: Merge overlapping snippets from one file before spending context budget
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Before retrieved snippets fill a context budget, merge hits from the same file whose line ranges overlap or touch into one contiguous block and drop repeats, then pack the budget greedily.

## Sources
- notes/items/arxiv-org-abs-2601-23254.md: GrepRAG: a model writes up to 10 rg commands as strict JSON, BM25 reranks hits against the local context, merge_overlapping_segments joins ranges, then a 4,096-token budget fills greedily

## History
- 2026-11-17 b80: created from GrepRAG
