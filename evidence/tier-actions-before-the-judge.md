---
name: Clear actions by fixed tiers before any model judge sees the rest
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before a model judges an action, allow tools that cannot change state and edits version control can undo; send only the rest to the judge. On entering unattended mode, drop broad allow rules that grant arbitrary code execution.

## Sources
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: three tiers; Bash(*), wildcarded interpreters and package-manager run commands dropped, narrow rules kept

## History
- 2026-11-16 b41: created from the Claude Code auto mode post
