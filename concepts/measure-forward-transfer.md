---
name: Measure whether earlier tasks help later ones
aliases: [forward transfer, continual-learning metrics]
kind: process
parent: ablation-ladder
io: {input: "tasks in a fixed time order", operation: "score task i+1 with vs without memory of task i", output: "forward-transfer number"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "whether cross-run memory earns anything", conditions: "needs enough ordered tasks for curriculum metrics; a few dozen are too few", evidence: "SWE-Bench-CL proposal; pi-Bench: removing earlier sessions of a dependency group cut Proactivity 9.5 points, Completeness only 2.5 (9 models, 3 runs)", cost: "ordered runs"}
relations:
  - {to: freeze-memory-before-scoring, type: contrasts, why: "this deliberately learns on the stream, so it measures learning rather than a frozen system"}
---
The ingredient is memory of earlier tasks: run tasks in order and score each with and without it. The gain can land on one outcome (finding unstated needs) and not another (finishing the work).

## Implementations
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL orders 273 SWE-Bench tasks per repo by time and reports forward and backward transfer
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench removes the earlier sessions a task depends on and re-scores only the final task

## History
- 2026-11-15 b1: created from SWE-Bench-CL
- 2026-11-15 s1: borrows_from ablation-ladder turned into parent; statement cut to what it adds; project-specific task count moved to consumption layer
- 2026-11-15 b3: refined with pi-Bench; first clean result; statement adds that the gain can show on one outcome and not another, so score several
