---
name: Drop tool responses from the middle until the summarizer fits
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When a history is too large for the summarizer itself, retry with 0, 10, 20, 50, then 100 percent of tool responses dropped, removing from the middle outward, where context is least likely to matter.

## Sources
- sources/repos/aaif-goose__goose.md: goose-context-management summarize.rs; unmeasured

## History
- 2026-11-17 b109: created from the goose repo study
