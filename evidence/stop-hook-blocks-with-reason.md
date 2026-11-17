---
name: A stop hook blocks the stop and returns its reason
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stop hook that exits 2 blocks the agent from stopping and sends its stderr back as the reason; the host caps this at eight blocks in a row.

## Sources
- notes/items/anthropic-com-engineering-claude-code-best-practices.md: the "Give Claude a check to run" section; unmeasured

## History
- 2026-11-16 b58: created from the Claude Code best practices page
