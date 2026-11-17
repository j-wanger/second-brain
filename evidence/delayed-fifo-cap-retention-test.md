---
name: Stress retention with a FIFO cap switched on after the peak
kind: technique
attached_to:
  - {to: evaluate-memory-over-time, as: technique}
---
Stress-test a memory's retention by capping its record store with FIFO eviction of the oldest records, switched on only after a set number of updates so a peak forms first.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: run_world_stream.py cap_onset; read, not run

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
