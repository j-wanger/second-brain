---
name: Extend an agent with proxies between client and agent
kind: technique
attached_to:
  - {to: extension-placement-sets-its-reach, as: technique}
---
Build agent extensions as proxies chained between the client and the agent, forwarding and possibly altering messages, so an extension can inject context or filter tools and responses, which a tool server sitting behind the agent cannot.

## Sources
- sources/repos/agentclientprotocol__agent-client-protocol.md: Agent Client Protocol proxy-chains RFD and schema (unmeasured)

## History
- 2026-11-17 b111: created from the Agent Client Protocol repo study
- 2026-11-17 f-b111: reattached from tool-interface-is-context to the new idea extension-placement-sets-its-reach (verifier b111, log 15745): a proxy chain does not carry out tuning a tool's interface by evaluation; statement unchanged
