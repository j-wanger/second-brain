---
name: Refresh a bot branch by re-applying its edit on the current base
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Refresh a bot branch by checking out the current base, re-applying the edit, rebuilding generated files such as lock files from scratch, and committing one fresh commit. Generated files are never merged.

## Sources
- notes/items/gh-renovatebot-renovate.md: processBranch in branch/index.ts and get-updated.ts; unmeasured

## History
- 2026-11-16 b47: created from the Renovate rebaseWhen study
