---
name: Chain worktree diffs so a failure names the check that changed files
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Take one worktree diff before the first check; each check's after-diff becomes the next one's before-diff, so a failure names the check that changed files, at one diff per check.

## Sources
- notes/items/gh-pre-commit-pre-commit.md: pre-commit's run command (read in code); git diff misses untracked files, so new files need a status listing too

## History
- 2026-11-16 b46: created from pre-commit
- 2026-11-16 f-b46: 'CI runs the same command over all files' removed from the statement (verifier b46, log 6753): it does not carry out chaining diffs; not recorded elsewhere
