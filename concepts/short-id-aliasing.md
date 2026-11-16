---
name: Give records short local IDs in the prompt
aliases: [integer ID aliasing]
kind: pattern
parent: null
hubs:
  - {hub: agent-grounding, edge: used_for, part: "citing real records without inventing IDs", conditions: null, evidence: "Mem0 design ('anti-hallucination'); not measured", cost: "a mapping step before and after the call"}
relations: []
---
When a model must refer to stored records, swap long IDs for small integers before the prompt and map them back after. Short IDs are harder to invent.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 replaces memory UUIDs with small integers in the extraction prompt

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 s1: project content moved to consumption layer
