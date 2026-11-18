---
name: Mark gaps inline in the source the test writer reads
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Show the test generator the module source with inline marks on each uncovered line, surviving mutant (with its operator) and failing test, so it sees every gap where it sits.

## Sources
- notes/items/arxiv-org-abs-2610-15964.md: prompts.py; marks such as NOT COVERED YET and SURVIVING MUTANT
- sources/repos/ccsnow127__TeSearch.md: repo prompts.py appends NOT COVERED YET, SURVIVING MUTANT and FAILING marks at the end of the line each refers to

## History
- 2026-11-16 b56: created from TeSearch
- 2026-11-17 b118: Sources line from the TeSearch repo; statement unchanged
