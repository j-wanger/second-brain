---
name: Grouping flaky tests by identical failing runs was enough
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
The clustering cut chosen per project was 0.00 or 0.01 in 7 of 10 projects: most systemic-flaky groups were tests with identical failing runs, so exact grouping gave what the tuned clustering did.

## Sources
- notes/items/arxiv-org-abs-2504-16777.md: Systemic Flakiness; the exact-grouping conclusion is the note's reading

## History
- 2026-11-16 b32: created from Systemic Flakiness
