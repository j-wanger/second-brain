---
name: Rerun only failed tests by replaying passed ones as no-ops
kind: technique
attached_to:
  - {to: freeze-accepted-stages, as: technique}
---
Record each passed test keyed by file, line and column; on the next run, replace each recorded pass with a no-op, so only the failed tests execute again.

## Sources
- notes/items/nodejs-org-api-test-html.md: --test-rerun-failures in reporter/rerun.js and test.js; the file process still starts and its top-level code still runs

## History
- 2026-11-16 b39: created from the Node.js test runner docs
