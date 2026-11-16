---
name: Tier checks before, in and after the merge queue
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Run lint, typecheck, build and affected unit tests on every push; stable integration tests in the queue, on the merge candidate; slow suites (end-to-end, performance, platform matrix) after merge, with fast revert or a feature-flag kill as the remedy.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: a synthesis of vendor posts; unmeasured

## History
- 2026-11-16 b40: created from Tian Pan's merge-queue post
