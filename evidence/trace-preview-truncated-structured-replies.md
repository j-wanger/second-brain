---
name: Shortened trace previews used as replies truncated graded JSON
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Reusing shortened trace previews (500 characters, 1000 for one harness) as the agent's structured reply silently truncated JSON and invalidated an apparently passing run; read in full, 7 of 15 replies exceeded the old limit.

## Sources
- sources/repos/proteus-evolve__Proteus.md: harness-roles pilot; the first acceptance was withdrawn; synthetic formatting tasks, one correction run, one model

## History
- 2026-11-18 b150: created from the Proteus repo study
