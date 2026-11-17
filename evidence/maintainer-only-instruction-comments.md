---
name: Give each instruction an ID and a frozen maintainer-only comment
kind: technique
attached_to:
  - {to: record-why-each-instruction-exists, as: technique}
---
Give each instruction a stable ID and a comment frozen at write time (round, quoted failure, rounds it recurred, approaches tried, replaced text), stripped by code before the executor sees the prompt; delete lines whose failure kept recurring, and duplicates.

## Sources
- notes/items/arxiv-org-abs-2608-11095.md: Section 4; only the commented arm got the deletion rule, so comment and rule cannot be separated

## History
- 2026-11-16 b61: created from arXiv 2608.11095
