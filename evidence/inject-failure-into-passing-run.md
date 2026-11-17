---
name: Label failure steps by injecting one bad action into a passing run
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
  - {to: label-first-unrecoverable-step, as: technique}
---
Take a passing run, replay its prefix byte-identically from cached tool observations, have the agent's own model produce one bad action, and keep the trace only if the run now fails; that step is the decisive error by construction.

## Sources
- notes/items/arxiv-org-abs-2607-09996.md: Who&When Pro, 15 frameworks and 26 benchmarks; the injection pipeline is not yet released, only the evaluation harness
- sources/repos/ag2ai__whowhen_pro.md: the Who&When Pro README: replay a successful trajectory to a chosen step, inject one realistic error, let the agent continue; 12,326 failed trajectories, pipeline not released

## History
- 2026-11-17 b79: created from Who&When Pro
- 2026-11-17 b110: Sources line from the Who&When Pro repo study
