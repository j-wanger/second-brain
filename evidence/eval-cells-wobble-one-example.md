---
name: Small agent-eval cells moved by about one example between CI runs
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Between two CI runs of one agent eval, per-cell pass rates moved by about one example under model nondeterminism (9/10 to 8/10, 6/6 to 5/6), so a threshold anchored on a single run fired on flake.

## Sources
- sources/repos/Arize-ai__phoenix.md: evals/pxi/thresholds.yaml; two runs, cells of a few examples; the per-cell overrides are an interim stopgap until re-baselining with k>=3

## History
- 2026-11-17 b88: created from the Phoenix repo
