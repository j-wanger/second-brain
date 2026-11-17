---
name: Recompute a judge's total from its parts; cap it by evidence
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
When every dimension score a judge gives is valid and only its addition is wrong, recompute the total from the components and record the repair. Reject any total above a per-case score ceiling, and require evidence references for a cap.

## Sources
- sources/repos/VectorSpaceLab__AgentSWE.md: runners/editing/control/result_judge.py

## History
- 2026-11-17 b108: created from the AgentSWE repo
