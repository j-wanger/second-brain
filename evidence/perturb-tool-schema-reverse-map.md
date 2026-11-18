---
name: "Perturb tool names and responses, and map calls back"
kind: technique
attached_to:
  - {to: score-under-meaning-preserving-changes, as: technique}
---
To test robustness to tool changes, wrap the environment: rename tool parameters and reshape tool responses the agent sees, and map its calls back to the original names, so the real environment and grading stay unchanged.

## Sources
- sources/repos/princeton-pli__hal-harness.md: hal/utils/taubench_perturbations.py wrapper for tau-bench; unmeasured in the repo

## History
- 2026-11-18 b149: created from the HAL harness repo study
