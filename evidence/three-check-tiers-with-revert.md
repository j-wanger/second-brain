---
name: Tier checks before, in and after the merge queue
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Run lint, typecheck, build and affected unit tests on every push; stable integration tests in the queue, on the merge candidate; slow suites (end-to-end, performance, platform matrix) after merge, with fast revert or a feature-flag kill as the remedy.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: a synthesis of vendor posts; unmeasured
- notes/items/docs-mergify-com-merge-queue-two-step.md: the Merge Queue Academy lists 'affected tests on the PR, full suite in the queue' among four splits

## History
- 2026-11-16 b40: created from Tian Pan's merge-queue post
- 2026-11-16 b65: Sources line from Mergify's two-step CI docs
