---
name: Give records short local IDs in the prompt
aliases: [integer ID aliasing]
kind: pattern
state: proposed
hubs:
  - {hub: agent-grounding, edge: used_for, part: "citing real records without inventing IDs", conditions: null, evidence: "Mem0 design ('anti-hallucination'); not measured", cost: "a mapping step before and after the call"}
  - {hub: nana-pi, edge: applies_to, part: "seat briefs and report-claim checkers that cite records", conditions: null, evidence: "proposed", cost: "under an hour"}
relations: []
---
When a model must refer to stored records, swap long IDs for small integers before the prompt and map them back after. Short IDs are harder to invent.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 replaces memory UUIDs with small integers in the extraction prompt

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 b2: hub edge moved from na-na to nana-pi: the seat is nana-pi's (hub alias), not na-na's
