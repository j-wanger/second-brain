---
name: Informal optimizer runs roughly doubled weak baselines
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
---
In informal runs, prompt optimization with bootstrapped demos trained on 500 multi-hop question pairs raised a search agent from 24% to 51%, and finetuning on bootstrapped successful traces raised a small model's classification score from 66% to 87%.

## Sources
- sources/repos/stanfordnlp__dspy.md: docs/docs/learn/optimization/optimizers.md; described as informal runs similar to the shown code on DSPy 2.5.29; no run count, seeds or variance

## History
- 2026-11-18 b157: created from the DSPy repo study
