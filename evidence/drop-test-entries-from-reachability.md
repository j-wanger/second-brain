---
name: Drop test entry points to find code only tests keep alive
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Run the reachability analysis with test files removed as entry points, excluding test helpers and fixtures, so code kept alive only by tests shows up as dead.

## Sources
- notes/items/gitnation-com-contents-dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code.md: Knip production mode; the speaker says over two-thirds of what this mode removed was such code; on a repo that loads code by path strings it flagged mostly false positives
- notes/items/knip-dev-features-production-mode.md: knip production mode drops test and tooling entry points and keeps only entries marked as production, so code kept alive only by tests shows as unused

## History
- 2026-11-16 b39: created from the Sentry dead-code talk
- 2026-11-16 b61: Sources line added from knip's production mode docs
