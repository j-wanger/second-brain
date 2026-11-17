---
name: A hash of a branch's inputs forces a rebuild when it changes
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Store a hash of the inputs a branch was built from; a mismatch forces a rebuild. Cache behind and conflict checks by the pair of branch and base commit.

## Sources
- notes/items/gh-renovatebot-renovate.md: process/write.ts and conflicts-cache.ts; unmeasured

## History
- 2026-11-16 b47: created from the Renovate rebaseWhen study
