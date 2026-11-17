---
name: Classify each run by one ordered rule
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Give each agent run exactly one outcome by a fixed priority: exceptions first, then solved, turn budget, finished-but-failing, voluntary stop.

## Sources
- notes/items/arxiv-org-abs-2607-22585.md: the scaffold-effect paper's analysis/collect.py maps exceptions to TIME, HANG or ERROR, then solved, MAX_TURNS, VERIFY (finish called but tests fail), and REASON

## History
- 2026-11-17 b71: created from cargo-mutants
- 2026-11-17 b71: widened to agent runs with the scaffold-effect paper's classifier (same batch, before finishing)
- 2026-11-17 f-b71: verifier b71 (log 11026): cargo-mutants Sources line moved to state-the-score-rule, which already held the mutant outcome rule; statement narrowed to the agent-run classifier its remaining source gives
