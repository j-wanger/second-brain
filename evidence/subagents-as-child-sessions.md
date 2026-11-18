---
name: Expose each subagent as a child session the client can cancel
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Expose each subagent as its own child session linked to the parent, with messages between sessions carried as session messages rather than tool-call content, so a client can render, attribute and cancel each worker.

## Sources
- sources/repos/agentclientprotocol__agent-client-protocol.md: Agent Client Protocol subagents RFD; otherwise agents flatten subagent activity into the parent, hide it or encode it in tool calls (unmeasured)
- sources/repos/slopus__happy.md: docs/competition/opencode/runtime-tracing.md: OpenCode runs a subagent as a child session with its own transcript and permissions (task and todo tools denied), resumable by child session id

## History
- 2026-11-17 b111: created from the Agent Client Protocol repo study
- 2026-11-18 b156: Sources line from the Happy repo study
