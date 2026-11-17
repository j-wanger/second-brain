---
name: Remove a test's exception entry in the commit that fixes it
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
When a flaky or skipped test is fixed in source, delete its status entry in the same commit, so the exception never outlives its cause.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-parallel-parallel-status.md: Node commit 8e51a6122 fixes a test's timing and deletes its status lines together; the file had 28 commits in 12 months, mostly marks and unmarks

## History
- 2026-11-16 b46: created from Node's parallel.status
