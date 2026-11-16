---
name: Agents copy retrieved past cases, errors included
aliases: [experience-following, error propagation]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "why stored experience quality matters", conditions: "short tasks, similarity retrieval, k=1 to 4; may be weaker for long coding runs", evidence: "memory-management study, four agents, GPT-4o-mini mainly", cost: null}
relations:
  - {to: abstract-over-concrete-memory, type: overlaps, why: "shared: agents copy concrete past cases; differs: that one says abstract to transfer, this one says gate records because copied errors spread"}
  - {to: self-correction-needs-external-signal, type: supports, why: "copying is why a bad add-time gate poisons memory"}
---
When a new task resembles a stored past run, the agent's output closely copies that run's output. A wrong record yields wrong outputs, and if those are stored too the error spreads.

## Implementations
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study logs prediction-to-memory distance and isolates propagation with an error-free memory variant
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning names misleading anchors from similar-looking memories as a main cause of harm in coding agents

## History
- 2026-11-15 b1: created from the memory-management study, partial overlap with abstract-over-concrete-memory
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; a coding-agent instance, weakening the short-task condition
- 2026-11-15 s1: project content moved to consumption layer
