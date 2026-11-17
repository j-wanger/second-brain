---
name: Run every test before merge, with no slow daily tier
kind: technique
attached_to:
  - {to: merge-gate-placement-by-merge-rate, as: technique}
---
Run all tests in the merge queue before merge, with no slow tests left to a daily run, since agents would break those daily tests every day; this needs fast machines.

## Sources
- notes/items/blog-exe-dev-replace-your-ci.md: the post has no data and names no batching, bisection or flake rule; place-dependent-reds-passed-pre-merge is a case where it would not have kept main green
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: the author's follow-up, citing Crawshaw: a failure found after merge loses the causing agent's intent, so run every test in the merge path (unmeasured)

## History
- 2026-11-16 b64: created from the exe.dev merge-queue post and the note's CI records
- 2026-11-16 b64: Sources line from Danjou's CI-for-agents post
- 2026-11-17 f-b64: moved from enforce-advice-at-action-points to merge-gate-placement-by-merge-rate (verifiers b64, logs 9917, 9990): the idea created in b64 for this exact gap
