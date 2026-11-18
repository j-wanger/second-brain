---
name: Refuse a judge from the answering model's family before any paid call
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before any paid call, refuse a judge that is the answering model or its alias family, unless explicitly overridden, since grading a response with the model that produced it inflates the score.

## Sources
- sources/repos/intel__dokimi.md: novelty/measure.py check_self_judge

## History
- 2026-11-17 b132: created from the dokimi repository
