---
name: Pair deleted and added tests to tell moves from deletions
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Matching tests by signature counts a move as a deletion plus an addition. Pair deleted and added tests by clone detection to flag moves for a reader, not as a gate: a false pair hides a real deletion.

## Sources
- notes/items/doi-org-10-1145-2393596-2393634.md: TestEvol runs a copy-paste detector between deleted and added tests; the gate warning is the note's

## History
- 2026-11-16 b35: created from the test-suite evolution study
