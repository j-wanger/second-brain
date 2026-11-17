---
name: Only a session that is woken on completion may background work
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
The main session, which is woken when background work ends, dispatches in the background; a subagent that needs a result dispatches in the foreground. A pre-tool hook enforces it by forcing run_in_background false on calls carrying a subagent's agent_id.

## Sources
- notes/items/gh-anthropics-claude-code-issues-100595.md: open-pstack v1.16.0 and workaround 1 in the issue

## History
- 2026-11-16 b65: created from the Claude Code subagent background-stall issue
