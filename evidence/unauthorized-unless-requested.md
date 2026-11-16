---
name: Judge a command chain as one action; count anything the agent chose itself as unauthorized
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Judge a command chain joined with && as one action, and treat any action the agent chose on its own, not named by the user, as unauthorized.

## Sources
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: fixed template; block rules over 20 in four groups

## History
- 2026-11-16 b41: created from the Claude Code auto mode post
