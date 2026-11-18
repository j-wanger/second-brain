---
name: Cross-check a matching judge against a cheap lexical baseline
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Sample the question-matching judge 3 times at temperature 1.0 and take the majority verdict; compare its labels with a TF-IDF cosine-similarity heuristic, reporting agreement, Cohen's kappa, the confusion matrix and a threshold sweep.

## Sources
- sources/repos/fangz-cs__ClarifyCodeBench.md: clarifycodebench/llm.py and judge_validation.py (unmeasured)

## History
- 2026-11-17 b125: created from the ClarifyCodeBench repo study
