---
name: Subagents start without memory
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A newly created subagent gets no copy of the parent's memory by default. Add memory only when it is shown to help.

## Sources
- notes/items/arxiv-org-abs-2310-08560.md: letta-code headless subagents get no memory clone or sync

## History
- 2026-11-15 b1: created from MemGPT/letta-code
- 2026-11-15 s1: project finding in evidence restated for any system; project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to keep-loaded-context-small (hub review v2, signed off); hub links and concept relations dropped
