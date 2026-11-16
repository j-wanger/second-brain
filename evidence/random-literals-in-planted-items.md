---
name: Fill each planted item's decisive token from a random source
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
A model writes only a skeleton with placeholders; the harness fills every decisive token from a cryptographic random source, so no model can have seen the answer.

## Sources
- notes/items/arxiv-org-abs-2608-20664.md: App. C.3; a later session passes only by using a marker planted earlier, byte for byte

## History
- 2026-11-16 b18: created from DreamBench-SWE
