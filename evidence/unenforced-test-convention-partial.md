---
name: "A test convention with no lint rule stayed partly followed"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A large project's guide tells tests to use a scaled-timeout helper, but no lint rule checks it: code search found the helper in about 202 test files and raw setTimeout in about 512 files of one test folder.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: Node core test/common; approximate code-search counts

## History
- 2026-11-16 b28: created, from Node's test/common
