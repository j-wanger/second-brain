---
name: Score an online decision on what it knew then
aliases: [no hindsight labels, re-run don't simulate]
kind: principle
parent: null
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "scoring decisions made over a stream (gates, classifiers, curators)", conditions: "the system can revise earlier labels after seeing later input", evidence: "PerMemBench structure-aware gate: F1 from the final note after all sessions, and gated results simulated by editing ungated snapshots; likely optimistic (inferred)", cost: "log each decision when made; re-run the system with the gate in place"}
relations:
  - {to: freeze-memory-before-scoring, type: overlaps, why: "shared: information from later must not flatter the score; differs: there the leak enters the agent's context, here it enters the grading of its past decisions"}
---
When a system decides as a stream goes by, grade each decision as it stood at that moment, and measure its effect by re-running with it in place. Labels revised later and outcomes simulated after the fact overstate it.

## Implementations
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench reads the structure-aware gate's labels only at the end and simulates gated memory by deleting writes from ungated snapshots (the case to avoid)

## History
- 2026-11-15 b3: created from PerMemBench
