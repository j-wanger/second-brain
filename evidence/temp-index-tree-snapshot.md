---
name: Snapshot a worktree through a copied git index
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Copy the git index to a temp file and run add-all and write-tree against the copy: the tree id fingerprints the worktree, untracked files included, without touching the staging area, and doubles as a progress signal.

## Sources
- notes/items/gh-jkeskikangas-pi-verified-goal.md: one pi extension; read, not run
- notes/items/gh-mykytastel-repopilot.md: a dirty tree is committed through a temporary GIT_INDEX_FILE and pinned under a private ref as the session baseline
- notes/items/gh-prateekmedia-pi-hooks.md: a checkpoint extension snapshots at each turn start through a temp index, commit-tree and a private ref per session turn
- sources/repos/jkeskikangas__pi-verified-goal.md: repo study, src/workspace.ts and src/state.ts: 5 consecutive runs with an unchanged tree id pause the goal

## History
- 2026-11-16 b14: created from pi-verified-goal
- 2026-11-16 b46: Sources line from RepoPilot
- 2026-11-16 b46: Sources line from pi-hooks
- 2026-11-17 b134: Sources line from the pi-verified-goal repo study
