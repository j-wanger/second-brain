---
name: Guard an agent's writes to a shared git store
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
An agent writing to a shared git store keeps it separate from the project, refuses to write unless the worktree is clean, stages named files only, never force-pushes, and pulls fast-forward only, stopping on failure.

## Sources
- notes/items/gh-agentmemoryrepo-agentmemoryrepo.md: skills/agent-memory-repo/SKILL.md
- sources/repos/AgentMemoryRepo__agentmemoryrepo.md: SKILL.md, clean worktree before an update, stage only changed paths, never force-push

## History
- 2026-11-17 b81: created from the Agent Memory Repo spec
- 2026-11-17 b86: Sources line from a second AgentMemoryRepo note
