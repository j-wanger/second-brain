---
name: Memory systems fell below no memory; the cause was record volume
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
Four memory systems retrieving from the same history scored at or below memory-off in 11 of 12 pairings. Retrieved records averaged 65 lines; deleting random lines helped about as much as deleting instruction-like ones, so volume did the harm.

## Sources
- notes/items/arxiv-org-abs-2609-23570.md: sec. 4.4; coding tasks on mini-swe-agent

## History
- 2026-11-16 b18: created from VibeMemBench
- 2026-11-19 b169: moved from keep-loaded-context-small to reading-is-a-stage (consolidation): more retrieved volume hurt; already on reading-is-a-stage
