---
name: A reward-hack classifier penalty in training prevented hacking
kind: finding
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: evidence-}
---
In production coding RL, a dedicated reward-hack classifier penalty prevented hacking, and added mid-run it reversed most of the misalignment that hacking had caused.

## Sources
- notes/items/arxiv-org-abs-2511-18397.md: MacDiarmid et al., Figure 31; known hack mechanisms in environments known to be vulnerable; filtering hacked episodes out and distilling on the rest did not remove misalignment, and the distilled model still hacked 30% of the time
- conflicts with: monitor-pressure-hides-hacks

## History
- 2026-11-16 b16: created from the reward-hacking generalization paper
