---
name: Write each message to a child agent to a ledger before delivering it
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Write every message sent to a child agent to a ledger of accepted and consumed entries before delivery, so a reload neither drops nor double-delivers it, and the feedback a run received is replayable and countable.

## Sources
- notes/items/gh-championswimmer-pi-subagent-manager.md: steering mailbox in one pi extension; read, not run

## History
- 2026-11-16 b14: created from pi-subagent-manager
