---
name: Use memory only after a memory-free attempt fails
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
aliases: [retry-on-fail, memory after failure]
---
The trigger is failure: run first with no memory, and retry with memory only if that attempt fails. Tasks the agent solves alone are never exposed to misleading memory.

## Sources
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap retry-on-fail schedule, compared against always-on memory and a per-task oracle schedule

## History
- 2026-11-15 b3: created from the Compliance Trap as a child of memory-timing-schedule
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to memory-timing-schedule (hub review v2, signed off); hub links and concept relations dropped
