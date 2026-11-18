---
name: A clarifying-question matching judge agreed closely with human labels
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A model judge that matched an agent's clarifying questions to annotated key questions agreed with human labels at Cohen's kappa 0.89.

## Sources
- sources/repos/fangz-cs__ClarifyCodeBench.md: judge_validation.py cites the paper's human validation; sample size not given in the repo; default judge gpt-4o

## History
- 2026-11-17 b125: created from the ClarifyCodeBench repo study
