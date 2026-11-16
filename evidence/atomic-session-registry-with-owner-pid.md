---
name: Keep a crash-safe session registry with owner pids
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Rewrite the session file on every change: re-read it, write a temp file, rename. Each record carries its owner pid; on restore, skip records whose owner is alive (a permission error counts as alive) or whose worktree is gone.

## Sources
- notes/items/gh-kbwo-ccmanager.md: sessionRestoreStore.ts and sessionRestorer.ts; restore re-runs the launch command and does not resume the conversation

## History
- 2026-11-16 b37: created from ccmanager
