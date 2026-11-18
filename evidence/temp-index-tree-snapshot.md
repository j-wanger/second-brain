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
- sources/repos/prateekmedia__pi-hooks.md: checkpoint-core.ts snapshots at turn start under refs/pi-checkpoints through GIT_INDEX_FILE, skipping untracked files over 10 MiB and untracked folders of 200+ files

## History
- 2026-11-16 b14: created from pi-verified-goal
- 2026-11-16 b46: Sources line from RepoPilot
- 2026-11-16 b46: Sources line from pi-hooks
- 2026-11-17 b134: Sources line from the pi-verified-goal repo study
- 2026-11-18 f-b134: jkeskikangas__pi-verified-goal line removed (verifier b134, log 18414): the same workspace snapshot of the same repository is cited twice
- 2026-11-18 b149: Sources line from the pi-hooks repo study
