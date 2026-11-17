---
name: Admit a past fix to memory only when its loop is closed
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Keep an issue-fix record only with an explicit issue-to-merged-PR link, a parsable diff and diagnostic anchors such as stack traces; drop threads whose technical-content ratio is under 0.2.

## Sources
- notes/items/arxiv-org-abs-2601-06789.md: MemGovern selection, paper 3.1.1; not ablated on its own

## History
- 2026-11-17 b72: created from MemGovern
