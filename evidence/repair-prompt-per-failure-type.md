---
name: Route a failing generated test to a repair prompt for its failure type
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Split failing generated tests into compile errors and assertion failures, and give each type its own fix prompt.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen unit_test_gen.py; six named fix strategies
- sources/repos/Amocy-Wang__MUTGEN.md: replication package: duplicate-method compile errors are fixed by renaming in code with no model call

## History
- 2026-11-16 b50: created from MutGen
- 2026-11-17 b87: refined with the MUTGEN repo note; statement unchanged
