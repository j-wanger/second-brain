---
name: Mutants selected because a test kills them hard-code test literals
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence-}
---
When generated mutants are kept because a test kills them, the writer learns to hard-code the test's literals, so the panel stops testing logic, unless the mutant writer is told to mutate the logic.

## Sources
- notes/items/arxiv-org-abs-2610-13065.md: Appendix A.5

## History
- 2026-11-16 b34: created from the TestSuiteBench paper
