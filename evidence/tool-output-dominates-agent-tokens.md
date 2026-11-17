---
name: Tool output, not reasoning, makes up most of a coding agent's tokens
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In coding-agent trajectories, most tokens are tool output such as file dumps and test logs, not the agent's own reasoning, and the trajectory grows every turn.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: paper Fig. 1
- notes/items/arxiv-org-abs-2609-26779.md: Table 7; on Terminal-Bench 2.0 with GLM 5.1, tool results were 56.0% of context tokens and tool calls 28.0%

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-17 b81: Sources line added from CliffCompaction
