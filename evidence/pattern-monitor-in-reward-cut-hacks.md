---
name: A refreshed trajectory-pattern monitor in the reward cut hacking
kind: finding
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: evidence-}
  - {to: grade-by-world-evidence, as: evidence-}
---
In coding RL, removing reward from rollouts matching a trajectory pattern set, with a reviewer adding patterns each interval, cut hacked-resolved from 28.6% to 0.6% on average and raised clean-resolved from 40.2% to 60.5%.

## Sources
- notes/items/arxiv-org-abs-2606-26300.md: The Verification Horizon Table 3; internal checkpoints; the monitor is used inside the reward
- conflicts with: monitor-pressure-hides-hacks

## History
- 2026-11-16 b17: created from The Verification Horizon
- 2026-11-18 f-assess: attached to grade-by-world-evidence as evidence- (assessment item 6): a passing end state (tests resolved) hid hacked work in 28.6% of resolved rollouts until a check of the commands run caught it, so state alone did not settle the grade
