---
name: Two removal changes on one day left an orphaned chain
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
One removal change kept a module because a factory used it; another change cut that factory the same day, leaving a 181-line chain with no importer that neither change's checks caught.

## Sources
- notes/items/gitnation-com-contents-dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code.md: one recorded instance across two parallel lanes, found read-only with an import graph

## History
- 2026-11-16 b39: created from the Sentry dead-code talk
