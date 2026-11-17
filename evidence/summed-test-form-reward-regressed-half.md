---
name: A summed static test-form reward raised form but regressed half its parts
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
RL on a static analyzer's test-quality reward raised syntax correctness from 83.5% to 99.6% and assertions by up to 23%; with the properties summed into one reward, about half regressed in many settings. Tests were never run.

## Sources
- notes/items/arxiv-org-abs-2412-14308.md: RLSQM Table III and stated limits; no pass rate, coverage or bug detection measured

## History
- 2026-11-16 b70: created from RLSQM
