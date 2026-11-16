---
name: "A hand-kept flaky-test list grew and kept old entries"
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
One project's hand-kept test status file held 23 PASS,FLAKY and 54 SKIP entries, each under an issue link, with linked issues about five years old: entries with no checked exit stay.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: Node test/parallel/parallel.status; age inferred from the issue number

## History
- 2026-11-16 b28: created, from Node's test status files
