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
- 2026-11-16 b65: Sources line from Mergify's two-step CI docs
- 2026-11-17 f-b65: Mergify Sources line removed (verifier b65, log 10141): its two-tier split runs the full suite in the queue, which does not support three tiers with slow suites after merge; carried by full-suite-once-on-merge-commit
