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

## History
- 2026-11-16 b26: created from Self-Play SWE-RL
