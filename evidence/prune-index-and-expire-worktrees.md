---
name: Bound memory by pruning the index by count and expiring worktrees by age
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Keep the memory index to its last N entries (default 50) and remove experiment worktrees older than a time-to-live (default 24h), so the store stays bounded.

## Sources
- sources/repos/ImprintLab__git-context-controller.md: scripts/gcc_cleanup.sh (unmeasured); recency alone decides what goes

## History
- 2026-11-17 b95: created from the git-context-controller repo study
