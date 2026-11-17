---
name: The role that reads tool output cost several times the planner
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
The executor cost a median 6.3x the planner, ranging from 2.1x to 13.8x, because it re-read its growing tool transcript every turn.

## Sources
- notes/items/arxiv-org-abs-2606-20629.md: AgentCARD Appendix B.3; the planner makes one call with no feedback, the executor runs up to 8 turns

## History
- 2026-11-17 b84: created from AgentCARD
