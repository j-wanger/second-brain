---
name: Agents copy retrieved past cases, errors included
aliases: [experience-following, error propagation]
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "why stored experience quality matters", conditions: "short tasks, similarity retrieval, k=1 to 4; may be weaker for long coding runs", evidence: "memory-management study, four agents, GPT-4o-mini mainly", cost: null}
  - {hub: na-na, edge: applies_to, part: "measure how similar a test designer's output is to records it was shown; high copying flags contamination", conditions: null, evidence: "proposed", cost: "cheap diagnostic"}
relations:
  - {to: abstract-over-concrete-memory, type: overlaps, why: "shared: agents copy concrete past cases; differs: that one says abstract to transfer, this one says gate records because copied errors spread"}
  - {to: self-correction-needs-external-signal, type: supports, why: "copying is why a bad add-time gate poisons memory"}
---
When a new task resembles a stored past run, the agent's output closely copies that run's output. A wrong record yields wrong outputs, and if those are stored too the error spreads.

## Implementations
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study logs prediction-to-memory distance and isolates propagation with an error-free memory variant

## History
- 2026-11-15 b1: created from the memory-management study, partial overlap with abstract-over-concrete-memory
