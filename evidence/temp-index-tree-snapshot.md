---
name: Snapshot a worktree through a copied git index
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Copy the git index to a temp file and run add-all and write-tree against the copy: the tree id fingerprints the worktree, untracked files included, without touching the staging area, and doubles as a progress signal.

## Sources
- notes/items/gh-jkeskikangas-pi-verified-goal.md: one pi extension; read, not run

## History
- 2026-11-16 b14: created from pi-verified-goal
