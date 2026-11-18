---
name: Normalize every agent provider into one flat session event protocol
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Map each agent provider's stream to one flat, provider-agnostic event protocol; subagent messages carry an adapter-generated subagent id, and a subagent message arriving before its parent's registration is buffered until the parent is known.

## Sources
- sources/repos/slopus__happy.md: docs/session-protocol.md; parent tool-call envelopes are optional; unmeasured

## History
- 2026-11-18 b156: created from the Happy repo study
