---
name: Check diff integrity rules by code, not by a judge
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Check integrity rules such as no test weakening, no off-scope files and no dependency churn on the diff with code, leaving the model judge only the criteria code cannot decide.

## Sources
- notes/items/arxiv-org-abs-2601-04171.md: the note's inference from the rubric's Integrity axis; not tested in the paper
- notes/items/arxiv-org-abs-2605-08366.md: SWE Atlas refactoring runs the suite before and after plus hidden tests, and rejects any change to a test file

## History
- 2026-11-16 b50: created from Agentic Rubrics
- 2026-11-16 b56: Sources line from SWE Atlas; statement unchanged
