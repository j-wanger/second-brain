---
name: Give records short local IDs in the prompt
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
aliases: [integer ID aliasing]
---
When a model must refer to stored records, swap long IDs for small integers before the prompt and map them back after. Short IDs are harder to invent.

## Sources
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 replaces memory UUIDs with small integers in the extraction prompt

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to quote-bound-judgment (hub review v2, signed off); hub links and concept relations dropped
