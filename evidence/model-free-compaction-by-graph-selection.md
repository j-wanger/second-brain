---
name: Compact by selecting from a memory graph instead of calling a summarizer
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Replace the compaction summarizer with code: keep pinned constraints, then nodes ranked by density, then excerpts chosen by personalized PageRank, plus a line counting spans recall can fetch. Budget 20% of the span, between 600 and 3000 bytes.

## Sources
- sources/repos/icyaaaww__dsh-soul.md: src/compaction.js; spans under 1200 bytes are not compacted; the output is labelled as data, not instructions

## History
- 2026-11-17 b132: created from the dsh-soul repository
