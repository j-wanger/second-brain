---
name: Record compaction as its own event, not an agent message
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Record each context compaction as its own ID-addressed event in the session timeline, with start, completion and an optional streamed summary of what was retained, rather than describing it in an ordinary agent message.

## Sources
- sources/repos/agentclientprotocol__agent-client-protocol.md: Agent Client Protocol session-compaction RFD; an agent message is "the wrong semantic shape" (unmeasured)

## History
- 2026-11-17 b111: created from the Agent Client Protocol repo study
