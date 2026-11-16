---
name: Sharing a module registry between test files was the biggest and riskiest win
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Letting opted-in test files share one module registry per worker was the largest single CI gain: the slowest shard fell from 300-379 s to about 195 s. The authors called the shared state their highest correctness risk.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Vitest isolate false, each file opted in by a comment; shared state risks failures that depend on test order
- notes/items/linear-app-now-ci-bottleneck-reworked.md: reported as about a 17% gain and the riskiest change; each eligible file carries an opt-in comment and teardown

## History
- 2026-11-16 b39: created from Linear's CI post
- 2026-11-16 b39: Sources line added from the second Linear note
