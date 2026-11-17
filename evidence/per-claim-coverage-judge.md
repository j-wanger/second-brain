---
name: Judge an open-ended answer claim by claim against expert claims
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Judge each expert claim as fulfilled (1.0), partially fulfilled (0.5) or not (0.0), average into a coverage score that passes at 0.75, and count numbers within 5% of the claimed value as matching.

## Sources
- sources/repos/Auto-CAP__AgentCAP.md: agent_cap/evaluators/gtfa_eval.py (unmeasured)

## History
- 2026-11-17 b88: created from the AgentCAP repo
