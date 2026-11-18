---
name: Failures shown to a proposer can crowd out what it already knew
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence-}
---
Shown four failures all in one input format, 0/55 proposals from a small model handled another format, against 27/55 with no feedback; swapping in one case of that format gave 55/55. A stronger proposer, or parent inheritance, removed the effect.

## Sources
- sources/repos/shangliy__lineage-is-memory.md: benchmarks/evolution/README.md, duration task, claude-haiku-5-5, 5 runs per cell, seed lineage only; Sonnet covered every format either way

## History
- 2026-11-18 b155: created from the lineage-is-memory repo study
