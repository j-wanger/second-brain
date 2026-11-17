---
name: The host caps how many times a stop hook can force the agent on
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When a stop hook can force the agent to continue, the host passes a flag saying a stop hook is already active and ends the turn anyway after 8 continuations in a row.

## Sources
- notes/items/code-claude-com-docs-en-hooks.md: documented behaviour

## History
- 2026-11-16 b43: created from the Claude Code hooks reference
