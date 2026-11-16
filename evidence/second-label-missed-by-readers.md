---
name: A new label goes unread by old readers
aliases: [flaky-new unseen]
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
After a second label for new flakes was added, two scripts still read only the old label and never saw new-flake files, so new flakes went unseen for weeks.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: found by Bun's prune lane

## History
- 2026-11-16 b8: created from Bun's flaky-tests list
