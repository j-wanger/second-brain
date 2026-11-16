---
name: Save working state before context is lost
aliases: [write state to disk before eviction]
kind: principle
parent: null
hubs:
  - {hub: context-window-limits, edge: used_for, part: "continuing work across eviction, compaction or a new session", conditions: "only matters if runs actually lose context", evidence: "see children", cost: "a write step and a read on resume"}
relations:
  - {to: capture-now-organize-later, type: contrasts, why: "forces capture at a fixed point rather than deferring it"}
  - {to: knowledge-moves-between-layers, type: supports, why: "the saved state is the layer that survives eviction"}
---
Before context is dropped by eviction, compaction or a session end, the agent writes what it must keep to durable storage, so the work can continue from it.

## Implementations
- child: checkpoint-at-milestones (the agent writes at milestones and reads first on resume)
- child: memory-pressure-warning (a context-use threshold triggers the write)
- bound: notes/items/arxiv-org-abs-2606-04329.md: MPBench: compaction summaries written to memory carry untrusted text unfiltered, and an attacker can push the compaction trigger

## History
- 2026-11-15 s1: created as the unstated shared idea of checkpoint-at-milestones and memory-pressure-warning (their overlaps relation named it: "the agent writes state to disk before losing context")
- 2026-11-15 b3: bounded with MPBench; statement unchanged; the forced write is also an injection channel
