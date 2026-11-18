---
name: Deliver one conversation's queued messages per turn
kind: technique
attached_to:
  - {to: deliver-messages-when-agent-idle, as: technique}
---
When an idle agent's queue holds messages from several conversations, deliver only the oldest conversation's messages as one batch per turn, so a private and a group exchange cannot blend into one answer; the rest run as later turns.

## Sources
- sources/repos/enes-alatas__spool.md: startTurn in actor.go

## History
- 2026-11-17 b123: created from the spool repo study
