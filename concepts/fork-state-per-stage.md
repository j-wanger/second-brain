---
name: Run each later stage on its own copy of a verified state
aliases: [snapshot and branch, stage isolation]
kind: process
parent: null
io: {input: "a multi-stage test (write, then use, then cleanup)", operation: "verify and snapshot the state after a stage; run each later stage on an independent copy", output: "per-stage results measured from the same starting bytes"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "measuring stages of a stateful run without one stage spoiling the next", conditions: "the state can be copied (files, store dump)", evidence: "MemSecBench write/execute/forget protocol; design, not ablated", cost: "a snapshot per stage and a copy per branch"}
relations:
  - {to: diff-persistent-state, type: overlaps, why: "shared: snapshot persistent state around a run; differs: that one diffs to see what changed, this one branches to isolate later stages"}
---
Snapshot the state after a stage and verify it, then run each later stage on a separate copy. A failure in one stage cannot then spoil the measurement of another.

## Implementations
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench runs execute on a copy of the verified poisoned store and forget on another independent copy

## History
- 2026-11-15 b3: created from MemSecBench
