---
name: Refuse a judge from the answering model's family before any paid call
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before any paid call, refuse a judge that is the answering model or its alias family, unless explicitly overridden, since grading a response with the model that produced it inflates the score.

## Sources
- sources/repos/intel__dokimi.md: novelty/measure.py check_self_judge
- sources/repos/kruthof__driftbench.md: judges/judge.py picks the judge by a cross-family rule, Anthropic subjects getting a different judge, with an explicit override for crossed-judge rescoring (unmeasured)

## History
- 2026-11-17 b132: created from the dokimi repository
- 2026-11-18 b136: Sources line added from the DriftBench repo study
