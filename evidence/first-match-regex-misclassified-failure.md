---
name: First-match regex classification named a harmless line as the cause
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: retry-only-on-the-cause, as: evidence+}
---
A CI failure parser that classifies each log by the first matching regex chose a harmless "fatal: No rebase in progress" line as the reason for real compile failures.

## Sources
- notes/items/gh-nodejs-reliability.md: node-core-utils ci_failure_parser.js, issue 1711; one reported issue

## History
- 2026-11-16 b22: created from Node.js reliability reports
