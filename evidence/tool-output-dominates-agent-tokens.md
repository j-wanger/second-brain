---
name: Tool output, not reasoning, makes up most of a coding agent's tokens
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In coding-agent trajectories, most tokens are tool output such as file dumps and test logs, not the agent's own reasoning, and the trajectory grows every turn.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: paper Fig. 1

## History
- 2026-11-16 b50: created from The Complexity Trap
