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
- sources/repos/TsinghuaISE__CoACT.md: CoACT README; observations were 45.7% of total tokens on SWE-bench Verified (the largest share, under half) and up to 67.8% on Terminal-Bench; models and runs not given

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-17 b81: Sources line added from CliffCompaction
- 2026-11-17 b107: Sources line from the CoACT repo
