---
name: Static reachability missed dynamically loaded code, and deletions broke at run time
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
A static import-graph analyzer reported dynamically loaded form modules as dead; forms deleted on its word broke at run time with no type error, and the fix was declaring that folder an entry.

## Sources
- notes/items/gitnation-com-contents-dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code.md: Sentry's require.context form loader; one recorded case
- notes/items/knip-dev-features-production-mode.md: knip's page, citing the same talk secondhand: a human reviewed every removal and auto-fix was skipped, because dynamic loading caused wrong deletions

## History
- 2026-11-16 b39: created from the Sentry dead-code talk
- 2026-11-16 f-b61: Sources line from knip's production-mode page (verifier b61, log 9456); statement unchanged
