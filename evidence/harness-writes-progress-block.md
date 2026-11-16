---
name: The harness writes the progress part of a stop report
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When an agent stops or hands off, the harness fills the progress and evidence lines from recorded state (commits, uncommitted files, last check commands with exit codes); the model writes only the remaining work.

## Sources
- notes/items/arxiv-org-abs-2610-31895.md: proposed by the note's author from the paper's pre-filled ticket template; transfer inferred

## History
- 2026-11-16 b13: created from ImpasseBench
