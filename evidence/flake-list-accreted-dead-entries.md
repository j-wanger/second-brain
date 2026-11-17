---
name: An unchecked flaky-test list accreted old and dead entries
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
In one project's status files, one platform section held 36 entries, the oldest linked to a 2019 PR; renamed tests left entries matching nothing until a hand cleanup, while the dead-entry warning flag stayed opt-in and unused.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-parallel-parallel-status.md: IBM i section; commit e0a3c37c3 cleanup; no build target passes --warn-unused

## History
- 2026-11-16 b46: created from Node's parallel.status
