---
name: Count repair cost as an early-exit agent would spend it
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
When estimating what sampling plus repair costs, repair one base program before sampling the next and stop counting tokens at the first passing candidate, so the cost matches an agent that exits on success.

## Sources
- sources/repos/theoxo__self-repair.md: paper/analysis/sample-and-estimate.py sequential-dfs mode

## History
- 2026-11-18 b159: created from the self-repair repo study
