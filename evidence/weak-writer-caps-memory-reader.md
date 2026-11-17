---
name: A strong reader could not recover what a weak memory writer dropped
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
A Zep memory store written by GPT-4o-mini scored 43-45% for every reader model; one written by Opus scored 66-87%: what the writer dropped, no reader recovered.

## Sources
- notes/items/arxiv-org-abs-2610-29823.md: MemoryTax §4, writers and readers crossed; one run per cell

## History
- 2026-11-16 b59: created from MemoryTax
