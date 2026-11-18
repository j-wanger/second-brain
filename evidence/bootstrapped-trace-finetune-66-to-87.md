---
name: Finetuning on bootstrapped traces raised a classifier from 66% to 87%
kind: finding
attached_to:
  - {to: finetune-on-agent-trajectories, as: evidence+}
---
In an informal run, finetuning GPT-4o-mini on bootstrapped chain-of-thought traces for the first 2000 Banking77 examples raised its classification score from 66% to 87%.

## Sources
- sources/repos/stanfordnlp__dspy.md: docs/docs/learn/optimization/optimizers.md, BootstrapFinetune; described as an informal run on DSPy 2.5.29; no run count, seeds or variance

## History
- 2026-11-18 f-b157: created (verifier b157, log 20908): split out of informal-optimizer-runs-raised-scores, since finetuning weights on traces is not organizing runs into reusable lessons
