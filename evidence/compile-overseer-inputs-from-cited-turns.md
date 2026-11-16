---
name: "Compile an overseer's input from cited worker turns, deterministically"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A reporter's claims must cite worker turns; a deterministic compiler rejects unknown citations, requires at least one, quotes each cited turn whole with its exact tool result, and never accumulates old reports.

## Sources
- notes/items/arxiv-org-abs-2608-28281.md: packet compiler; the paper never checks whether reporter summaries were wrong or stale

## History
- 2026-11-16 b42: created from the runtime-controller benchmark
