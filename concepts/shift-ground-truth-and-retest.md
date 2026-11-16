---
name: Change the ground truth, then retest
aliases: [four-phase protocol, staleness test]
kind: process
io: {input: "agent with memory + a task set whose answers can be revised", operation: "learn, test frozen, change the ground truth, learn again, test frozen", output: "how much stored context goes stale and hurts"}
state: proposed
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "whether a memory or context element goes stale and hurts", conditions: "needs a second, revised ground truth per task", evidence: "PAHF: 40 and 20 simulated users; pre-only memory fell below no memory after the swap", cost: "one revised spec per task set"}
  - {hub: na-na, edge: applies_to, part: "revise a module's intent with the same interface, then rescore a memory gene", conditions: null, evidence: "proposed", cost: "about one module's authoring"}
relations:
  - {to: planted-ground-truth, type: overlaps, why: "shared: known answers make scoring exact; differs: this changes the answers between phases to measure staleness"}
  - {to: freeze-memory-before-scoring, type: borrows_from, why: "test phases run with memory frozen"}
  - {to: drop-stale-before-exposure, type: supports, why: "measures the harm stale memory does"}
---
To learn whether stored context goes stale and hurts, learn, test with memory frozen, then change the ground truth, learn again and retest. One scored run cannot show this.

## Implementations
- notes/items/arxiv-org-abs-2602-16173.md: PAHF swaps each persona for an evolved version between learning phases

## History
- 2026-11-15 b2: created from PAHF, partial overlap with planted-ground-truth
