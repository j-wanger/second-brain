---
name: Score a stop rule by cost per retained solve, charging lost successes
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Set the stop threshold so at most a target share of successful runs would be killed, then replay completed runs offline, charging execution up to the stop, every check and every lost success, and report cost per retained solve.

## Sources
- notes/items/arxiv-org-abs-2610-25525.md: stoploss/policy.py; targets of 2, 5 or 10%; the step-count baseline runs through the same code
- sources/repos/TIGER-AI-Lab__StopLoss.md: policy.py calibrates on each successful run's maximum checkpoint score; checks from tool step 5, every 3 steps; nominal rates 0.02, 0.05 and 0.10

## History
- 2026-11-16 b67: created from StopLoss
- 2026-11-17 b106: Sources line from the StopLoss repo; statement unchanged
