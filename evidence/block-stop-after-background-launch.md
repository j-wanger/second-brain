---
name: Block a subagent's first stop after it launched background work
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A subagent-stop hook blocks the first stop when the subagent's last tool call launched background work, so it cannot hand back a promise to wait as its final report.

## Sources
- notes/items/gh-anthropics-claude-code-issues-100595.md: workaround 2 in the issue

## History
- 2026-11-16 b65: created from the Claude Code subagent background-stall issue
