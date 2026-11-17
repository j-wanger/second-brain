---
name: Every tool call declares the objects it reads and writes
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
Each tool call names the objects it reads and writes through typed parameters, so a runtime can track conflicts between agents; bash is disallowed because it has no footprint.

## Sources
- notes/items/arxiv-org-abs-2606-15376.md: CoAgent Sec. 5.1 and 6.1; banning bash changes the agent under study

## History
- 2026-11-17 b75: created from CoAgent
