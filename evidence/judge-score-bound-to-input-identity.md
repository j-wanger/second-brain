---
name: Bind a judge score to its input identity; never resample
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Key each model-judge scoring to its inputs, the delivery digest, judge source digest, model and effort. A scoring directory allows one invocation: reuse a completed response, and mark an interrupted one unresolved instead of resampling.

## Sources
- sources/repos/VectorSpaceLab__AgentSWE.md: runners/editing/control/execution_scoring.py

## History
- 2026-11-17 b108: created from the AgentSWE repo
