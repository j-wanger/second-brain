---
name: Gate a subagent delegation before it goes out; on return the gate can only warn
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Check the delegation going out to a subagent and deny it if needed; on return, review the subagent's actions, which can then only raise a warning, since they have already run.

## Sources
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: subagent handoff in the action classifier; unmeasured

## History
- 2026-11-16 b41: created from the Claude Code auto mode post
