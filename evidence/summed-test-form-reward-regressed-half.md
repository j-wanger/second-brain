---
name: Summing test-quality properties into one RL reward regressed about half of them
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
RL on a static analyzer's test-quality properties summed into one reward was unstable: about half the optimized properties regressed in many settings. Tests were never run.

## Sources
- notes/items/arxiv-org-abs-2412-14308.md: RLSQM Table III and stated limits; no pass rate, coverage or bug detection measured

## History
- 2026-11-16 b70: created from RLSQM
- 2026-11-17 f-b70: the form gains removed from the statement and name (verifier b70, log 10800): b70's store_gap said no idea covers them, so they stay unattached; the file now holds only the combined-reward regression
