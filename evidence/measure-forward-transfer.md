---
name: Measure whether earlier tasks help later ones
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
aliases: [forward transfer, continual-learning metrics]
---
The ingredient is memory of earlier tasks: run tasks in order and score each with and without it. The gain can land on one outcome (finding unstated needs) and not another (finishing the work).

## Sources
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL orders 273 SWE-Bench tasks per repo by time and reports forward and backward transfer
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench removes the earlier sessions a task depends on and re-scores only the final task
- sources/repos/thomasjoshi__agents-never-forget.md: repo code: forward transfer as the mean per-task success difference between memory-on and memory-off runs; tasks ordered per repository by creation date and difficulty, dependencies marked by shared modified files

## History
- 2026-11-15 b1: created from SWE-Bench-CL
- 2026-11-15 s1: borrows_from ablation-ladder turned into parent; statement cut to what it adds; project-specific task count moved to consumption layer
- 2026-11-15 b3: refined with pi-Bench; first clean result; statement adds that the gain can show on one outcome and not another, so score several
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to ablation-ladder (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-18 b159: Sources line from the agents-never-forget repo study; statement unchanged
