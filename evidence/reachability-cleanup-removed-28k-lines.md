---
name: Reachability-based cleanup removed about 3% of a frontend codebase
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
In one large frontend that passed its type checks, import-graph dead-code removal took out about 28,000 lines, roughly 3% of the codebase, over 50 PRs in a few weeks.

## Sources
- notes/items/gitnation-com-contents-dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code.md: Sentry talk, read from a summary; a podcast by the same speaker says 20,000 lines, gap unexplained
- notes/items/knip-dev-features-production-mode.md: knip's production-mode page cites the same talk for the 28,000 removed lines, secondhand; it gives neither the 3% nor the 50 PRs

## History
- 2026-11-16 b39: created from the Sentry dead-code talk
- 2026-11-16 f-b61: Sources line from knip's production-mode page (verifier b61, log 9456); statement unchanged
