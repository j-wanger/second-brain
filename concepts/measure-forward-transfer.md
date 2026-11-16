---
name: Measure whether earlier tasks help later ones
aliases: [forward transfer, continual-learning metrics]
kind: process
io: {input: "tasks in a fixed time order", operation: "score task i+1 with vs without memory of task i", output: "forward-transfer number"}
state: proposed
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "whether cross-run memory earns anything", conditions: "enough ordered tasks; na-na's 3 modules x 24 bugs are too few for curriculum metrics", evidence: "SWE-Bench-CL proposal; no clean result yet", cost: "ordered runs"}
relations:
  - {to: ablation-ladder, type: borrows_from, why: "a with/without comparison applied along a task stream"}
  - {to: freeze-memory-before-scoring, type: contrasts, why: "this deliberately learns on the stream, so it measures learning rather than a frozen system"}
---
Run tasks in a fixed order and compare each task's score with and without memory of the earlier ones. Only this shows whether memory across runs pays off.

## Implementations
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL orders 273 SWE-Bench tasks per repo by time and reports forward and backward transfer

## History
- 2026-11-15 b1: created from SWE-Bench-CL
