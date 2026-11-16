---
name: Flag code that holds the visible tests' expected outputs verbatim
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Flag source files where expected-output literals from the visible tests appear verbatim, a sign of a lookup table keyed on test inputs.

## Sources
- notes/items/arxiv-org-abs-2605-21384.md: proposed by the note's author after the SpecBench lookup-table case; inferred and untested

## History
- 2026-11-16 b13: created from SpecBench
