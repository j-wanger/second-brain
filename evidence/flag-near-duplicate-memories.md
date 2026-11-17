---
name: Flag near-duplicate memories for merge by weighted similarity
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Flag two memories for merge when their weighted similarity, content 50%, title 35%, tags 15%, reaches 0.4.

## Sources
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: src/broca/consolidate.rs; Jaccard similarity; unmeasured

## History
- 2026-11-17 b89: created from the Boucle repo note
- 2026-11-17 f-b89: verifier b89 (log 13298): moved from memory-index-retrieve-read (a taxonomy a dedup threshold does not carry out) to capture-now-organize-later, where the store's consolidation techniques sit
