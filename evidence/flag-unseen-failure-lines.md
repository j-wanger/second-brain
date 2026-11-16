---
name: Flag a failure line not seen recently as new
aliases: [NEW failure tag, failure line cache]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Keep a cache of failure lines seen in the last 21 days, and tag a failure whose line is not in it as new, so it is not assumed to be a known flake.

## Sources
- notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md: Treeherder's LINE_CACHE_TIMEOUT_DAYS = 21; the docs say it finds nearly all regressions and many flakes (unmeasured)

## History
- 2026-11-16 b9: created from the Treeherder Confirm Failure note
