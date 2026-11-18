---
name: Review a patch with staged explanations and fixed deductions
kind: technique
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: technique}
---
Have a model explain the issue, code, patch and new issues before an integer score: 0 for the wrong function, minus 2 for new issues, minus 1 per contradiction with the code. Score correctness only, not style.

## Sources
- sources/repos/SWE-Gym__SWE-Gym.md: scripts/moatless-verifier/prompts.py; how well it scores patches is unmeasured

## History
- 2026-11-17 b104: created from the SWE-Gym repo study
