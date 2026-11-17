---
name: Agent instruction files grow and regrow after rewrites
kind: finding
attached_to:
  - {to: record-why-each-instruction-exists, as: evidence+}
---
Across 1,867 repos, instruction count grew +226% over a file's life (+4.9 net per commit); 77.3% of deletions came from wholesale rewrites or moves, files regrew from 59.5% to 91.5% within 10 commits, and deletion hazard fell with age.

## Sources
- notes/items/arxiv-org-abs-2608-11095.md: Section 3; the multi-author hazard fit is exploratory

## History
- 2026-11-16 b61: created from arXiv 2608.11095
