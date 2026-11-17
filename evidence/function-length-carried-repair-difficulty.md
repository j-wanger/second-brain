---
name: Function length, more than call-graph reach, predicted rewrite success
kind: finding
attached_to:
  - {to: understanding-not-editing-limits-agents, as: evidence-}
---
When agents rewrote a named corrupted function, each +1 SD of its line count cut success odds about 55% and of call-graph centrality about 20%; McFadden R² was 0.221 combined, 0.216 for line count alone.

## Sources
- notes/items/arxiv-org-abs-2506-00172.md: Breakpoint remove mode; line count also tracks local complexity, and static metrics did not explain discovery-mode difficulty

## History
- 2026-11-16 b70: created from Breakpoint
