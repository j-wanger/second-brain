---
name: Giving reviewers diff coordinates instead of the diff cost more turns
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Handing reviewers coordinates to fetch the change instead of the inlined diff cost 32% more turns, 27% more tool calls and 3x the git calls per round, so the diff stayed inlined.

## Sources
- sources/repos/VirtusLab__orca.md: run-cost development plan; the underlying study read eight recorded runs, and a critique overturned parts of its first analysis

## History
- 2026-11-17 b108: created from the Orca repo
