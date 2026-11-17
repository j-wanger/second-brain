---
name: Diff repeated runs of one task to find where they first diverge
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For each task run several times, compare every pair of trajectories: whether outcome and patch differ, and the first step where the number or names of tool calls differ, to locate where run-to-run randomness enters.

## Sources
- sources/repos/ASSERT-KTH__vestige.md: non_determinism.py, applied to temperature-0 runs

## History
- 2026-11-17 b86: created from the vestige repo
