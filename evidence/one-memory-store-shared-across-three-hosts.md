---
name: One memory store served three agent harnesses in every writer and reader pair
kind: finding
attached_to:
  - {to: memory-store-outlives-the-harness, as: evidence+}
---
One memory store shared by three agent harnesses passed all 9 ordered writer and reader pairs, and pooled net contribution over no memory rose from 2/36 to 13/36 (p=0.0074).

## Sources
- sources/repos/tigerless-labs__agent-memory.md: README; 36 pooled items; the full protocol is said to live in docs/experiments.md, which is not in git history

## History
- 2026-11-18 f-b159: created (verifier b159, log 21237): the cross-host result is not a recall score about decomposing memory operations, so it moved off memory-index-retrieve-read into its own finding on a new idea
