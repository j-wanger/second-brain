---
name: Cascade judges cheapest first, with per-judge untrusted capabilities
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Ask the cheapest judge first and send only its uncertain questions to the next tier. Each judge's profile lists capabilities it is not trusted on; those get a neutral answer every policy reads as unsure.

## Sources
- notes/items/gh-qybaihe-mu.md: src/cascade.ts; the authors' docs say small judges compress probabilities and need such trust lists (unmeasured)

## History
- 2026-11-16 b38: created from mu
