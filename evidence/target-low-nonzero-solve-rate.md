---
name: Favour generated tasks that are rarely but sometimes solved
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Reward a task generator most when the solver's solve rate is low but not zero, about 0.2, with a small penalty for tasks always or never solved.

## Sources
- notes/items/arxiv-org-abs-2512-18552.md: Self-Play SWE-RL App. A.1
- notes/items/arxiv-org-abs-2512-18552.md: this solver-feedback reward barely beat a binary consistency reward (Sec. 3.5)
- notes/items/gh-leaplabthu-absolute-zero-reasoner.md: AZR rewards the proposer 1 minus the solve rate over 8 samples, zero for never-solved or invalid tasks, and -0.5 for zero learnability
- sources/repos/LeapLabTHU__Absolute-Zero-Reasoner.md: AZR reward_managers.py, 1 minus the solve rate over n_samples=8, 0 when no sample solves it

## History
- 2026-11-16 b26: created from Self-Play SWE-RL
- 2026-11-17 b70: Sources line added, from Absolute Zero Reasoner
- 2026-11-17 b98: Sources line added, from the Absolute Zero Reasoner repo study
