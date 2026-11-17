---
name: Apply model edit blocks only when every block checks
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
The model returns SEARCH/REPLACE blocks; code checks that each block exists and is unique, returns an error otherwise, and writes the file only after every block applies.

## Sources
- notes/items/arxiv-org-abs-2604-26102.md: SWE-Edit _apply_edits; an empty SEARCH block means rewrite the whole file

## History
- 2026-11-16 b51: created from SWE-Edit
