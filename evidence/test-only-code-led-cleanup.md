---
name: Code kept alive only by tests made up most of one cleanup
status: dropped
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
  - {to: selective-repair, as: evidence+}
---
In one large codebase, excluding test entry points found over two-thirds of the 28,000 lines removed, counting tests deleted with the code; a person reviewed every removal and auto-fix was skipped, because dynamic loading caused wrong deletions.

## Sources
- notes/items/knip-dev-features-production-mode.md: Sentry talk via its GitNation page, secondhand

## History
- 2026-11-16 b61: created from knip's production mode docs
- 2026-11-16 f-b61: dropped (verifier b61, log 9456): the two-thirds share, the 28,000 lines and the wrong deletions from dynamic loading all come from the Sentry talk already in the store (drop-test-entries-from-reachability, reachability-cleanup-removed-28k-lines, static-reachability-missed-dynamic-loads); knip's page added as Sources lines there
