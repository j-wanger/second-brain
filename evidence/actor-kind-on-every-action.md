---
name: Tag every action with its actor kind before any policy needs it
kind: technique
attached_to:
  - {to: record-actor-of-every-action, as: technique}
---
When agents and people act on one shared session, carry an actor tag (terminal, browser or agent) on every action from the protocol's first version, before any policy reads it, so later attribution rules change behaviour, not the schema.

## Sources
- sources/repos/modem-dev__hunk.md: packages/hunk/src/session/reviewProtocol.ts; interpreted by nothing yet (unmeasured)

## History
- 2026-11-18 b142: created from the Hunk repo study
- 2026-11-18 f-b142: verifier b142 (log 19320): attached to the new idea record-actor-of-every-action instead of write-provenance-gate, which covers memory writes
