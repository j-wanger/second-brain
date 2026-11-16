---
name: Reflection reads the train set; selection reads only validation
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
In reflective prompt optimization the train set feeds reflection and the validation set only scores candidates. With no validation set, warn that the run overfits; keep validation small but representative of the target tasks.

## Sources
- notes/items/gh-stanfordnlp-dspy.md: GEPA in DSPy's compile docstring, which warns above 35 validation items; unmeasured

## History
- 2026-11-16 b23: created from DSPy
