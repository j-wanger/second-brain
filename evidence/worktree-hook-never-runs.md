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
- notes/items/gh-re-cinq-shift-log.md: init run from a linked worktree writes hooks into .git/worktrees/<name>/hooks, which git does not read (inferred from code and git docs, not run)
- notes/items/github-blog-open-source-git-highlights-from-git-2-54.md: .git/hooks and local config sit in the common git dir, so one install there covers every worktree (inferred from git rev-parse --git-common-dir; not tested per worktree)

## History
- 2026-11-16 b9: created from the git-secrets note
- 2026-11-16 f-b47: Sources line from the shift-log study (verifier b47, log 6946: logged but never written)
- 2026-11-16 b66: Sources line added from the Git 2.54 config-hooks study
