---
name: A planted bug killed by a test that never ran it flags grader noise
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
In a mutation grader, a planted bug "killed" by a test that never executed the mutated lines cannot come from deterministic code; treat it as nondeterminism or leakage in the grader, and count only covered kills.

## Sources
- notes/items/doi-org-10-1145-3180155-3180164.md: proposed by the note from DeFlaker's rule; needs per-test coverage in the grader; untested

## History
- 2026-11-16 b64: created from the DeFlaker study note
