---
name: Steer mid-turn input or queue it, never drop it
kind: technique
attached_to:
  - {to: deliver-messages-when-agent-idle, as: technique}
---
Input sent while the agent works is either steered into the running turn at its next safe point without an interrupt, or held in a one-slot queue sent after the turn; a failed steer falls back to the queue.

## Sources
- sources/repos/K9i-0__ccpocket.md: docs/design/input-delivery.md and sdk-process.ts; steered messages do not yet appear in resumed history (unmeasured)

## History
- 2026-11-17 b97: created from the ccpocket repo study
