---
name: Compact and retry once on a context-length error
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Wrap the model provider so a context-length-exceeded error compacts the history into one summary message and retries the same request once.

## Sources
- sources/repos/aaif-goose__goose.md: goose-context-management provider.rs; unmeasured

## History
- 2026-11-17 b109: created from the goose repo study
