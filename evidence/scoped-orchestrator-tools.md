---
name: Scope an orchestrator agent's tools to one workspace and keep it from coding
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
An orchestrator agent drives workers through a tool server that refuses operations outside one configured workspace and refuses a coding turn in the orchestrator's own session; turns are fire-and-poll, returning an execution id.

## Sources
- sources/repos/BloopAI__vibe-kanban.md: crates/mcp task_server tools; unmeasured

## History
- 2026-11-17 b89: created from the vibe-kanban repo note
