---
name: Generate tool-server instructions from the live tool list
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Build a tool server's instructions from its live tool list, and tell the agent to use list or read tools first when it needs IDs or current state, followed by the sorted tool names.

## Sources
- sources/repos/BloopAI__vibe-kanban.md: crates/mcp/src/task_server/handler.rs; unmeasured

## History
- 2026-11-17 b89: created from the vibe-kanban repo note
