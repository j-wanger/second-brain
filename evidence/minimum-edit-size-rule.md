---
name: Each candidate must target enough tasks to be readable
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Each candidate declares the failure clusters it targets, covering at least 2 tasks or 0.06 headroom, since a single-task edit's ceiling of 1/n_tasks sits below run-to-run noise; records are append-only.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/hypotheses.py; written after every edit aimed at one task; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
