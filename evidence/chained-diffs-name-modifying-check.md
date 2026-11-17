---
name: Chain worktree diffs so a failure names the check that changed files
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Take one worktree diff before the first check; each check's after-diff becomes the next one's before-diff, so a failure names the check that changed files, at one diff per check. CI runs the same command over all files.

## Sources
- notes/items/gh-pre-commit-pre-commit.md: pre-commit's run command (read in code); git diff misses untracked files, so new files need a status listing too

## History
- 2026-11-16 b46: created from pre-commit
