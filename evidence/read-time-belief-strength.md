---
name: Derive belief strength at read time, with supersession winning
kind: technique
attached_to:
  - {to: memory-fit-for-use, as: technique}
---
Derive a memory's belief strength when read from its evidence: distinct-session breadth rather than raw count, recency weighting and live contradictions, capped at 0.95. An explicit supersession always wins, so a popular wrong belief cannot outvote a correction.

## Sources
- sources/repos/akitaonrails__ai-memory.md: shipped off by default; unproven, since the benchmark corpus writes no evidence rows

## History
- 2026-11-17 b111: created from the ai-memory repo study
