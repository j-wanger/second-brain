---
name: A results table left out the cell where a fix did worse
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
---
A context lab's README table omitted that its prune-the-wrong-note fix passed 80% on one model, below the unfixed clash cell's 100%; the full results file shows both.

## Sources
- sources/repos/PromtEngineer__context-rot-lab.md: results_final.txt against README.md; 5 runs per cell, so one failed run separates the cells; the authors do not discuss it

## History
- 2026-11-17 b102: created from the context-rot-lab repo note
