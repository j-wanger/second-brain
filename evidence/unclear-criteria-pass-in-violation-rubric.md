---
name: A violation rubric drops unclear criteria and passes on ambiguity
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
When a model checks a natural-language rule over a trajectory, rate each criterion clear pass, clear fail or unclear, discard the unclear ones, and pass when evidence is ambiguous or missing, so the violation log only informs.

## Sources
- sources/repos/microsoft__agentrx.md: agentrx/invariants/static_invariant_generator.py; the log feeds a failure judge rather than blocking anything (unmeasured)

## History
- 2026-11-18 b141: created from the AgentRx repo study
