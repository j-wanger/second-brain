---
name: Rewrite the tool-use instruction from good and bad inputs contrasted
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Split training inputs into good and bad by the metric, have a model contrast them and the actions taken, then rewrite the tool-use instruction from that feedback, at most 3 paragraphs and keeping the prior guidelines.

## Sources
- sources/repos/stanfordnlp__dspy.md: dspy/teleprompt/avatar_optimizer.py (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
