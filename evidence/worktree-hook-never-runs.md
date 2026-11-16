---
name: A hook installed in a linked worktree's git dir never runs
aliases: [worktree hook path]
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
With git 2.50.1, a hook installed to the git dir from a linked worktree lands in a per-worktree folder and never runs; the shared hooks folder is the one git reads.

## Sources
- notes/items/gh-awslabs-git-secrets.md: verified in one scratch repo; git-secrets' default install writes there; git rev-parse --git-path hooks gives the shared folder

## History
- 2026-11-16 b9: created from the git-secrets note
