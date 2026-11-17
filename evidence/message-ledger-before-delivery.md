---
name: Write each message to a child agent to a ledger before delivering it
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Write every message sent to a child agent to a ledger of accepted and consumed entries before delivery, so a reload neither drops nor double-delivers it, and the feedback a run received is replayable and countable.

## Sources
- notes/items/gh-championswimmer-pi-subagent-manager.md: steering mailbox in one pi extension; read, not run
- notes/items/code-claude-com-docs-en-agent-teams.md: Claude Code agent teams: one mailbox file per agent; a send counts as done only after the write to the recipient's file succeeds

## History
- 2026-11-16 b14: created from pi-subagent-manager
- 2026-11-17 f-b72: verifier b72 (log 11112): Sources line from the agent teams docs, moved from deliver-messages-when-agent-idle; statement unchanged
