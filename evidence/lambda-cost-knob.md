---
name: Fit one cost penalty per budget instead of retraining the router
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Pick the action maximising its predicted success minus λ times its cost, and choose the smallest λ whose mean cost on a calibration set fits the budget, so one router serves many budgets without retraining.

## Sources
- notes/items/arxiv-org-abs-2607-19338.md: CodeRescue §3.3-3.4; the script uses a Hoeffding margin rather than the paper's conformal one, and may leak test costs into calibration
- sources/repos/Qijia-He__agent-budget-control.md: conformal/scripts/crc_on_holdout_usd.py scans lambda breakpoints and keeps the smallest whose calibration mean cost is under the budget minus a Hoeffding margin (delta 0.05)

## History
- 2026-11-16 b51: created from CodeRescue
- 2026-11-17 b102: Sources line from the agent-budget-control repo (paper already stored)
