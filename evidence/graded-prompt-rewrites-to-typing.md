---
name: "Rewrite the task prompt at graded strengths, up to real user typing"
kind: technique
attached_to:
  - {to: score-under-meaning-preserving-changes, as: technique}
---
Have a model write meaning-preserving rewrites of each task at four strengths: synonyms and formality, reordering, conversational rewrites with implicit information, and realistic user typing with typos, abbreviations and lowercase.

## Sources
- sources/repos/princeton-pli__hal-harness.md: VariationStrength levels MILD, MEDIUM, STRONG and NATURALISTIC at temperatures 0.7 to 0.9; unmeasured in the repo

## History
- 2026-11-18 b149: created from the HAL harness repo study
