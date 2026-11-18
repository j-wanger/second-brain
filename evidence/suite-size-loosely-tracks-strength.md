---
name: Test count barely tracked suite strength
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In two example search runs, seed suites of 30 to 37 tests scored 0.44 to 0.71 while suites of 7 and 21 tests scored 1.0; on one module, top-quality suites ranged from 7 to 87 tests.

## Sources
- notes/items/arxiv-org-abs-2610-15964.md: the shipped example runs' result.json, read by the note author
- sources/repos/ccsnow127__TeSearch.md: repo README example table: delivered suites of 7 and 21 tests at quality 1.000 on search, where the largest tried had 102 and 124 tests; gpt-5.4, one run per module

## History
- 2026-11-16 b56: created from TeSearch
- 2026-11-17 b118: Sources line from the TeSearch repo README; statement unchanged
