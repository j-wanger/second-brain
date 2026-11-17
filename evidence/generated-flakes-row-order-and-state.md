---
name: "Generated flaky tests mostly assumed row order or leaked state"
kind: finding
attached_to:
  - {to: flaky-defect-sits-in-the-test, as: evidence+}
---
Of 115 labelled flaky generated tests, 63% assumed row order without ORDER BY (all DuckDB) and 10% leaked state through a reused helper with no cleanup; the rest were concurrency, I/O and randomness.

## Sources
- notes/items/arxiv-org-abs-2601-08998.md: root-cause labelling

## History
- 2026-11-16 b55: created, from the DBMS generated-test flakiness note
