---
name: Add one irrelevant item and measure the damage
aliases: [prompt poisoning probe, distractor tolerance]
kind: process
io: {input: "fixed task + one unrelated past record", operation: "run with and without the record", output: "change in the task outcome"}
state: proposed
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "how fragile a context element is to noise", conditions: "measure outcome (pass rate, mutants caught), not text drift", evidence: "SWE-Bench-CL: one unrelated issue-patch pair shifted output ~0.45 embedding distance", cost: "one extra variant run"}
  - {hub: na-na, edge: applies_to, part: "distractor-tolerance check per gene", conditions: "only if memory genes are revisited", evidence: "proposed", cost: "one generation cell"}
relations:
  - {to: long-context-degrades, type: supports, why: "measures that effect one item at a time"}
---
To see how much stray context hurts, insert one unrelated record into an otherwise fixed prompt and measure the change in outcome.

## Implementations
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL prepends one unrelated issue-and-patch pair and measures solution drift

## History
- 2026-11-15 b1: created from SWE-Bench-CL
