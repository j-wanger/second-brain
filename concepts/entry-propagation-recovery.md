---
name: Inject at different steps to see where memory takes hold
aliases: [E-P-R, entry / propagation / recovery]
kind: process
parent: ablation-ladder
io: {input: "a fixed memory text and a multi-step task", operation: "paired runs with no memory, memory at step 1 only, at every step, and from a later step", output: "whether memory changes the first action, carries forward, and whether the agent recovers"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "locating the stage at which memory helps or harms", conditions: "multi-step tasks (effect absent at 3 steps); compliance judged by an LLM in the source", evidence: "Compliance Trap: sign-flip permutation tests and paired bootstrap CIs over same-seed greedy runs", cost: "four runs per task and model"}
relations:
  - {to: exposure-checkpoints, type: overlaps, why: "shared: varying when content is given to diagnose a failure; differs: that one varies the gap after the evidence, this varies the step of injection within one run"}
  - {to: separate-retrieval-from-use, type: supports, why: "splits use into followed or not, and damage given followed"}
---
The ingredient is the injection step, with the text fixed: memory at step 1 shows entry, at every step shows propagation, from a later step shows recovery. Score whether the agent followed it apart from the outcome when it did.

## Implementations
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap early, persistent and late schedules with Recommendation Compliance Rate and Damage Per Compliance against a paired no-memory run

## History
- 2026-11-15 b3: created from the Compliance Trap as a child of ablation-ladder
