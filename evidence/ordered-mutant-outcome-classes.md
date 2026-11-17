---
name: Classify each run by one ordered rule
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Give each run exactly one outcome by a fixed priority: for a mutant, unviable (build fails), then timeout, then caught, then missed; for an agent run, exceptions first, then solved, turn budget, finished-but-failing, voluntary stop.

## Sources
- notes/items/gh-sourcefrog-cargo-mutants.md: cargo-mutants src/outcome.rs; caught.txt, missed.txt, unviable.txt, timeout.txt plus outcomes.json; a timeout is never a catch
- notes/items/arxiv-org-abs-2607-22585.md: the scaffold-effect paper's analysis/collect.py maps exceptions to TIME, HANG or ERROR, then solved, MAX_TURNS, VERIFY (finish called but tests fail), and REASON

## History
- 2026-11-17 b71: created from cargo-mutants
- 2026-11-17 b71: widened to agent runs with the scaffold-effect paper's classifier (same batch, before finishing)
