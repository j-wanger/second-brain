---
name: On overflow, drop the oldest whole step and retry, then give up
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When a call exceeds the context window, drop the oldest complete step (thought, tool, arguments and observation together) from the trajectory and retry, up to 3 attempts, then raise an error.

## Sources
- sources/repos/stanfordnlp__dspy.md: dspy/predict/react.py (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
