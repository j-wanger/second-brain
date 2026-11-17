---
name: Label a test flaky when it failed several unrelated changes
kind: technique
attached_to:
  - {to: fix-the-flaky-head, as: technique}
---
A daily report ranks tests that failed more than one PR in the last 100 CI runs; a test is marked flaky only after a month of flaking with nobody on it, and only with an issue open.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-parallel-parallel-status.md: the Node reliability process as summarized in the note
- notes/items/gh-nodejs-node-pull-65562.md: no fixed threshold; counts ran from 15 PRs down to 2, and the floor for a mark was two unrelated changes with one failure signature

## History
- 2026-11-16 b46: created from Node's parallel.status
- 2026-11-16 b46: Sources line from Node PR 65562
