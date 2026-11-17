---
name: A test fixture owns and kills every child the test started
kind: technique
attached_to:
  - {to: descendant-holds-the-handle, as: technique}
---
A test fixture records every child process the test starts, kills them all at teardown, and prints their output only when the test did not pass.

## Sources
- notes/items/gh-microsoft-playwright-blob-main-tests-config-commonfixtures-ts.md: Playwright's childProcess fixture; the note also reads a parent-exit kill that is registered and removed in the same tick, so it never fires (inferred, not run)

## History
- 2026-11-17 b83: created from the Playwright child-process fixture study
