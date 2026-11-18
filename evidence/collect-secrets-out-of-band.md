---
name: Collect secrets out of band, never through the conversation
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Collect secrets and credentials through an out-of-band flow, such as a URL the user opens, whose inputs never enter the protocol, client or model context. Never fall back to a form or turn text; fail instead.

## Sources
- sources/repos/agentclientprotocol__agent-client-protocol.md: Agent Client Protocol elicitation RFD; elicitation is kept separate from permission requests (unmeasured)

## History
- 2026-11-17 b111: created from the Agent Client Protocol repo study
