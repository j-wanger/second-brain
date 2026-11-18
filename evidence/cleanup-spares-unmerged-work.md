---
name: Cleanup never removes a dirty worktree or an unmerged branch
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Agent worktree cleanup never removes a dirty worktree and deletes a branch only once it is merged.

## Sources
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: src/agents/cleanup-policy.ts

## History
- 2026-11-16 b45: created from the pi-cowboy study
- 2026-11-17 b122: Sources line from the pi-cowboy repo note
- 2026-11-17 f-b122: verifier b122 (log 17017): pi-cowboy repo Sources line removed; the earlier pi-cowboy line already cites the same cleanup policy (cleanup-policy.ts)
