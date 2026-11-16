---
name: Add one irrelevant item and measure the damage
aliases: [prompt poisoning probe, distractor tolerance]
kind: process
parent: ablation-ladder
io: {input: "fixed task + one unrelated past record", operation: "run with and without the record", output: "change in the task outcome"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "how fragile a context element is to noise", conditions: "measure outcome (pass rate, mutants caught), not text drift", evidence: "SWE-Bench-CL: one unrelated issue-patch pair shifted output ~0.45 embedding distance", cost: "one extra variant run"}
relations:
  - {to: long-context-degrades, type: supports, why: "measures that effect one item at a time"}
  - {to: exposure-checkpoints, type: overlaps, why: "shared: unrelated material is added and the damage measured; differs: that one varies how much piles up over time"}
  - {to: paired-noisy-variant, type: overlaps, why: "shared: one perturbation on fixed input; differs: that one distorts the relevant content itself"}
---
The added ingredient is one unrelated record in an otherwise fixed prompt; the change in outcome shows how much stray context hurts.

## Implementations
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL prepends one unrelated issue-and-patch pair and measures solution drift

## History
- 2026-11-15 b1: created from SWE-Bench-CL
- 2026-11-15 b2: overlaps added to sibling probes exposure-checkpoints and paired-noisy-variant
- 2026-11-15 s1: placed under ablation-ladder (a one-rung ladder with a noise ingredient); statement cut to what it adds; project content moved to consumption layer
