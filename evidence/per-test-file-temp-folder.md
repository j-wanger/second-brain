---
name: Give each test file its own temp folder, removed by the runner
kind: technique
attached_to:
  - {to: tests-own-their-data, as: technique}
---
Point TMP, TEMP and TMPDIR at a folder per test file; the runner removes it after the file exits, with retries, and reports any failure by file, so leftovers trace to the test that made them.

## Sources
- notes/items/gh-isaacs-rimraf.md: the note's own test runner; it counts about 370 recursive deletes in test folders that run while the test's children may still live (inferred cost of not using one home)
- notes/items/gh-nodejs-node-blob-main-test-common-tmpdir-js.md: test/common/tmpdir.js names each folder .tmp. plus the test serial or thread id; only the process that created it removes it at exit, so children can share it

## History
- 2026-11-16 b37: created from rimraf
- 2026-11-16 b37: Sources line from Node test/common/tmpdir.js
