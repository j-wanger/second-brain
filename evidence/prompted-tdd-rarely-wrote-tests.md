---
name: Asking for tests first rarely produced tests; harness enforcement did
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Prompting a model to write tests first put tests in 2 of 64 patches (3.1%); when the harness enforced the test step with graph-selected tests, all 95 non-empty patches had tests and generation rose to 95%.

## Sources
- sources/repos/pepealonso95__TDAD.md: EXPERIMENTS.md, 100 instances; generation only, no resolution; enforcement came with a different pipeline; a summary table in the same file gives inconsistent 23% and 20% test inclusion

## History
- 2026-11-18 b148: created from the TDAD repo study
