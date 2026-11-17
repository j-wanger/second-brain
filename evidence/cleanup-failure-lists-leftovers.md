---
name: A failed cleanup lists what was left and fails the test
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When removing a test's temp folder fails, print the folder, list the entries left behind with a hint at the likely holder, and rethrow, so the test fails loudly and names what held the folder.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-common-tmpdir-js.md: onexit() in test/common/tmpdir.js; the NFS hint
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: the same helper removes with bounded retries, recursive and force, leaves the folder first, and on failure prints the blocking files and rethrows

## History
- 2026-11-16 b37: created from Node test/common/tmpdir.js
- 2026-11-17 b78: Sources line from the Node fs.rm docs study
