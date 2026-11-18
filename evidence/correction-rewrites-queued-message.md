---
name: Apply an edit or deletion to the queued copy an agent has not read
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
When a user edits or deletes a message, send the correction to every agent the original reached; where the unread original still waits in an agent's queue, rewrite or remove it there, so no turn is spent on the correction.

## Sources
- sources/repos/enes-alatas__spool.md: correctWaiting in actor.go, ADR-0055

## History
- 2026-11-17 b123: created from the spool repo study
