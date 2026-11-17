---
name: A per-swarm folder with shared and per-agent files
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Give each swarm one folder with shared findings and questions files, one notes file per agent and one shared benchmark script so every agent's numbers compare; a rejected git push signals a conflict.

## Sources
- notes/items/gh-agentmemoryrepo-agentmemoryrepo.md: README swarm example; described, not measured
- sources/repos/AgentMemoryRepo__agentmemoryrepo.md: README swarm example, with git rejecting the second conflicting push; unmeasured

## History
- 2026-11-17 b81: created from the Agent Memory Repo spec
- 2026-11-17 b86: Sources line from a second AgentMemoryRepo note
