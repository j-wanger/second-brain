---
name: Steer mid-turn input or queue it, never drop it
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
Input sent while the agent works is either steered into the running turn at its next safe point without an interrupt, or held in a one-slot queue sent after the turn; a failed steer falls back to the queue.

## Sources
- sources/repos/K9i-0__ccpocket.md: docs/design/input-delivery.md and sdk-process.ts; steered messages do not yet appear in resumed history (unmeasured)
- sources/repos/tiann__hapi.md: the peer messaging tool asks the sender to choose queue for updates that can wait and steer for time-sensitive findings such as invalidated assumptions (unmeasured)

## History
- 2026-11-17 b97: created from the ccpocket repo study
- 2026-11-17 f-b97: verifier b97 (log 14120): moved from deliver-messages-when-agent-idle, whose idea forbids mid-turn steering, to the new idea busy-agent-input-steered-or-queued
- 2026-11-18 b159: Sources line from the HAPI repo study; statement unchanged
