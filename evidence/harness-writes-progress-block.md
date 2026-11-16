---
name: The harness writes the progress part of a stop report
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When an agent stops or hands off, the harness fills the progress and evidence lines from recorded state (commits, uncommitted files, last check commands with exit codes); the model writes only the remaining work.

## Sources
- notes/items/arxiv-org-abs-2610-31895.md: proposed by the note's author from the paper's pre-filled ticket template; transfer inferred
- notes/items/gh-anthropics-claude-code-issues-75036.md: proposed: on a stall kill, print the worktree's git status and diff stat so the next brief starts from what the killed worker left

## History
- 2026-11-16 b13: created from ImpasseBench
- 2026-11-16 b20: Sources line from the agent stall-watchdog issue
