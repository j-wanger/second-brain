---
merged_into: triage-each-failing-property
name: Triage a failing test in three steps before reporting it
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Before reporting a failure as a bug, check that it reproduces, that the input is legal given the callers, and that the property is one the code claims; a false alarm sends the writer back to rewrite the test.

## Sources
- notes/items/arxiv-org-abs-2610-34487.md: Agentic-PBT prompt hypo.md, part 4; true-positive rate on sampled failures still only 30%

## History
- 2026-11-16 b56: created from the property-test writers study
- 2026-11-16 m-b55: merged into triage-each-failing-property (b56, the same hypo.md triage of a failing property test)
