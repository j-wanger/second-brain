---
name: "A shared helper throws on any unknown property"
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Export a shared test helper behind a proxy that throws on any unknown property, so a misspelled flag fails loudly instead of reading as undefined and silently passing.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: Node test/common/index.js

## History
- 2026-11-16 b28: created, from Node's test/common
