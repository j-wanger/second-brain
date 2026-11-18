---
name: Correct a judge's pass rate with its measured TPR and TNR
kind: technique
attached_to:
  - {to: surrogate-scores-cut-eval-labels, as: technique}
---
Estimate the true pass rate as (p_obs + TNR - 1) / (TPR + TNR - 1), TPR and TNR from human labels, clipped to [0, 1], with a bootstrap interval; invalid when TPR + TNR - 1 nears 0.

## Sources
- sources/repos/hamelsmu__evals-skills.md: skills/validate-evaluator/SKILL.md, the Rogan-Gladen formula; raising TPR narrows the interval more than raising TNR, since a low TPR shrinks the divisor (unmeasured)

## History
- 2026-11-17 b130: created from the evals-skills repo study
