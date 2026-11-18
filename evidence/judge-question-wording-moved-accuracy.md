---
name: Rewording a small judge question moved its accuracy far more than state shape
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence+}
---
With one small local judge and the same state, rewording only the yes/no question moved accuracy on 31 labelled messages from 42% to 68% to 74%; enumerations, quantifiers and compound conditions fell to chance.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/03-local-judge.md; one 322M multilingual checkpoint on a hand-labelled bench, called a wiring and wording check-up by the authors; state shape changed results by at most 2 questions

## History
- 2026-11-18 b151: created from the mu repo study
