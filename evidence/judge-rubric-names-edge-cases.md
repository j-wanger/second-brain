---
name: A binary judge's rubric states how edge cases grade
kind: technique
attached_to:
  - {to: judge-criteria-over-judge-model, as: technique}
---
Give a true-or-false answer judge explicit rules for edge cases: a partly wrong answer, such as one with a typo, is false; extra supporting text that keeps the correct answer is true. Cap its output at 100 tokens.

## Sources
- sources/repos/chroma-core__context-rot.md: evaluate_niah_extension.py and llm_judge.py (unmeasured)

## History
- 2026-11-17 b118: created from the context-rot repo study
