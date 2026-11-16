---
name: Moving examples out lost rules that lived only in examples
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence-}
---
After compression, 14.0% of skills got worse and 4.7% were true losses, mainly from example-as-specification: a rule that lives only inside an example is moved out of the loaded body with it.

## Sources
- notes/items/arxiv-org-abs-2603-29919.md: SkillReducer regression analysis

## History
- 2026-11-16 b32: created from SkillReducer
