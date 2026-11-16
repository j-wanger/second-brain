---
name: Subagents start without memory
aliases: []
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "what a fresh subagent inherits", conditions: "default until memory is shown to help", evidence: "letta-code default; one finding that past memories did not help coding subagents (cited in source)", cost: "repeats work a memory could have saved"}
relations:
  - {to: bounded-recent-memory, type: supports, why: "both find that accumulated memory adds little for bounded tasks"}
---
A newly created subagent gets no copy of the parent's memory by default. Add memory only when it is shown to help.

## Implementations
- notes/items/arxiv-org-abs-2310-08560.md: letta-code headless subagents get no memory clone or sync

## History
- 2026-11-15 b1: created from MemGPT/letta-code
- 2026-11-15 s1: project finding in evidence restated for any system; project content moved to consumption layer
