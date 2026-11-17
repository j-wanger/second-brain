---
name: A retry-style deflake caused the same test's later race
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
One test needed four fixes over four years; the 2022 deflake, which rewrote a file every 500 ms until a restart was seen, itself caused the race fixed in 2026.

## Sources
- notes/items/gh-nodejs-node-pull-63361.md: test-watch-mode-inspect history from PR 45060 to PR 63361; one test's history, the last fix validated only by local passes

## History
- 2026-11-17 b68: created from Node PR 63361
