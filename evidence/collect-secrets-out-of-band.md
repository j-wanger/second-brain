---
name: Collect secrets out of band, never through the conversation
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Collect secrets and credentials through an out-of-band flow, such as a URL the user opens, whose inputs never enter the protocol, client or model context. Never fall back to a form or turn text; fail instead.

## Sources
- sources/repos/agentclientprotocol__agent-client-protocol.md: Agent Client Protocol elicitation RFD; elicitation is kept separate from permission requests (unmeasured)
- sources/repos/vercel-labs__agent-browser.md: trust-boundaries.md: the user saves cookies to a file and gives the path; errors never echo values, and a secret pasted into chat stops the agent (unmeasured)

## History
- 2026-11-17 b111: created from the Agent Client Protocol repo study
- 2026-11-18 b162: Sources line from the agent-browser repo study; statement unchanged
