---
name: "Credit added tests only if they are bound to the patch, run and pass"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Pass an added-tests check only if the patch changes tests the agent authored, the selected tests are bound to those paths, and they run more than zero tests and pass on the patch.

## Sources
- sources/repos/SYSUSELab__RepoNorm.md: evaluation/delivery.py (unmeasured)

## History
- 2026-11-17 b104: created from the RepoNorm repo study
