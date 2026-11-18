---
name: An informal optimizer run roughly doubled a weak baseline
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
---
In an informal run, prompt optimization with bootstrapped demos trained on 500 multi-hop question pairs raised a search agent from 24% to 51%.

## Sources
- sources/repos/stanfordnlp__dspy.md: docs/docs/learn/optimization/optimizers.md; described as informal runs similar to the shown code on DSPy 2.5.29; no run count, seeds or variance

## History
- 2026-11-18 b157: created from the DSPy repo study
- 2026-11-18 f-b157: verifier b157 (log 20908): the BootstrapFinetune 66% to 87% result split out to its own finding, bootstrapped-trace-finetune-66-to-87, on finetune-on-agent-trajectories; finetuning weights is not reusing lessons in context; name and statement narrowed to the prompt-optimizer run
