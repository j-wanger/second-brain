---
name: Flag near-duplicate memories for merge by weighted similarity
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
Flag two memories for merge when their weighted similarity, content 50%, title 35%, tags 15%, reaches 0.4.

## Sources
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: src/broca/consolidate.rs; Jaccard similarity; unmeasured

## History
- 2026-11-17 b89: created from the Boucle repo note
