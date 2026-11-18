---
name: A sub-call budget whose error says to aggregate in code
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Cap the model calls a code-writing agent makes from its sandbox per run (default 50), counting each batched prompt; past the cap, raise an error, fed back to the model, telling it to aggregate in code instead.

## Sources
- sources/repos/stanfordnlp__dspy.md: dspy/predict/rlm.py (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
