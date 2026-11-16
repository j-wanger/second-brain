---
name: Leave a temp folder before removing it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Change directory out of a temp folder before removing it, since Windows will not remove a live process's working folder; retries cover handle lag after a child exits, not a live working folder or a running child.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-common-tmpdir-js.md: onexit() calls process.chdir(testRoot) "to avoid possible EBUSY"; an earlier shell-out to rmdir was removed six months later

## History
- 2026-11-16 b37: created from Node test/common/tmpdir.js
