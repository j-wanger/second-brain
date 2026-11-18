---
name: Cleanup never removes a dirty worktree or an unmerged branch
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Agent worktree cleanup never removes a dirty worktree and deletes a branch only once it is merged.

## Sources
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: src/agents/cleanup-policy.ts
- sources/repos/electric-dragon-80000v__pi-cowboy.md: README: cleanup refuses running agents too, and only a human menu action, never the agent's tool, can force removal

## History
- 2026-11-16 b45: created from the pi-cowboy study
- 2026-11-17 b122: Sources line from the pi-cowboy repo note
