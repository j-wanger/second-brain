---
name: Scope a stop-time check to changed files and give it a hard timeout
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Keep a check that runs when the agent stops short and bounded: run it only on changed files, and give it a hard timeout.

## Sources
- notes/items/arxiv-org-abs-2605-08435.md: the note's reading of 16 committed Stop hooks, such as a lint run with a 120 s timeout and a script that checks changed files only

## History
- 2026-11-17 b82: created from the coding-agent configuration dataset (arXiv 2605.08435)
