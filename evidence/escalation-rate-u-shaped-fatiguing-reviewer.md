---
name: In one simulation with a fatiguing reviewer, danger let through was U-shaped in the escalation rate
kind: finding
attached_to:
  - {to: controls-follow-cost-level, as: evidence+}
---
In a simulation of a fatiguing human reviewer, danger let through was U-shaped in the share of actions escalated: escalating everything was strictly worse than the optimum, and the optimum shifted with reviewer capacity.

## Sources
- sources/web/arxiv-2606-08919.md: Turan; the author states the inverted-U is simulated, not measured, under an assumed fatigue curve on 125 hand-labelled actions with moderate risk agreement (kappa 0.52); results demonstrate the instrument, not population estimates

## History
- 2026-11-24 b183: created; evidence+ on controls-follow-cost-level, whose Notes keep level A small because approvers stop reading: sending everything to a person let more danger through than a small escalated set, while escalating too little also did
