---
name: A probe of a tool-output cap stayed inconclusive because firing was not logged
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Comparing a 100 KB and a 30 KB tool-output cap on 12 tasks was inconclusive: raw output length and whether truncation fired were never logged, so the cap could not be shown to have bound.

## Sources
- notes/items/arxiv-org-abs-2609-11987.md: §5.4, App. E; tool results were stored only as 2,000-char previews

## History
- 2026-11-16 b18: created from Harness or Model?
