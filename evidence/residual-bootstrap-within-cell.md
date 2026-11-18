---
name: Inflate within-cell residuals when bootstrapping runs
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For a fixed-task interval, resample centred residuals within each system-task cell of R runs, scaled by sqrt(R/(R-1)), to remove plain resampling's variance deficit; warn when over 10% of cells have one run, since those add no variance.

## Sources
- sources/repos/rohithreddybc__agentstats.md: bootstrap.py fixed_tasks scheme, citing Davison and Hinkley; library code, unmeasured

## History
- 2026-11-18 b153: created from the agentstats repo study
