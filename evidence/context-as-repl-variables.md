---
name: Keep large inputs as interpreter variables and show only their metadata
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Hold large inputs as interpreter variables and show the model only each one's name, type, length and a short preview; it pulls pieces in by code. Interpreter output is cut head and tail at 10_000 characters, stating the omitted count.

## Sources
- sources/repos/stanfordnlp__dspy.md: docs/docs/diving-deeper/rlm.md and dspy/primitives/repl_types.py (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
