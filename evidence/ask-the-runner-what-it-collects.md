---
name: Ask the test runner what it will collect
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Classify tests by content, such as what they import, not by filename, and ask the test runner which tests it will collect instead of re-implementing its glob matching.

## Sources
- notes/items/gh-ark0n-codeman.md: check-browser-test-excludes; read, not run
- notes/items/arxiv-org-abs-2610-29143.md: filename-stem matching credits tests that never touch the changed logic, and one match marks the whole change covered; declared requirement links are stronger

## History
- 2026-11-16 b36: created from Codeman
- 2026-11-16 b65: Sources line from the VeeReview paper
