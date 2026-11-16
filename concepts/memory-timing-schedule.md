---
name: When memory is used is a design choice of its own
aliases: [retrieval timing, exposure time, null retrieval]
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "when memory is written and read during a task", conditions: null, evidence: "survey framing; no experiment", cost: null}
  - {hub: na-na, edge: applies_to, part: "gene = element x exposure time maps onto this axis: absent, at start, on request, after an event", conditions: null, evidence: "existing design; survey gives prior-art names per cell", cost: "near zero"}
relations:
  - {to: small-always-loaded-layer, type: overlaps, why: "shared: preload vs fetch on request; differs: this is the whole schedule axis, including never and on a trigger"}
  - {to: memory-index-retrieve-read, type: supports, why: "timing is a choice at each operation"}
---
Memory can act never, once at task start, on a trigger, on the agent's request, or every step. That schedule is its own choice; short- and long-term memory are just different schedules.

## Implementations
- notes/items/arxiv-org-abs-2512-13564.md: memory survey section 2.2 derives short vs long term from when formation, evolution and retrieval run, naming null and t=0 retrieval

## History
- 2026-11-15 b2: created from the memory survey, partial overlap with small-always-loaded-layer
