---
name: Client instructions reach the system level by an explicit mode
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
A client adds session instructions at system level by an explicit mode: append, always supported, or opt-in override, which replaces only the agent's own default instructions, never tools or permissions. An unsupported mode returns an error, never a fallback.

## Sources
- sources/repos/agentclientprotocol__agent-client-protocol.md: Agent Client Protocol system-prompt RFD and schema (unmeasured)

## History
- 2026-11-17 b111: created from the Agent Client Protocol repo study
