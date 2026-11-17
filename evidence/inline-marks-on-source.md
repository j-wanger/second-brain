---
name: Mark gaps inline in the source the test writer reads
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Show the test generator the module source with inline marks on each uncovered line, surviving mutant (with its operator) and failing test, so it sees every gap where it sits.

## Sources
- notes/items/arxiv-org-abs-2610-15964.md: prompts.py; marks such as NOT COVERED YET and SURVIVING MUTANT

## History
- 2026-11-16 b56: created from TeSearch
