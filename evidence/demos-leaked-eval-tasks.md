---
name: Injected demonstrations leaked eval tasks
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
A raw-trajectory memory arm first scored 39/50 (78%) because 3 of 50 eval tasks appeared verbatim in the injected trajectories; with the pool filtered by task description it scored 66%.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: sciworld shortcut-contamination summary; gpt-5.4-mini, single run per pool

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
