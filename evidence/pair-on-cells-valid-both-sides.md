---
name: Compare candidates only on cells valid on both sides
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
When some rollouts fail for infrastructure reasons, treat them as missing evidence, not zero, and compute every promotion input from cells valid for both baseline and candidate; unpaired cells go only to audit, and an empty pairing fails closed.

## Sources
- sources/repos/rsi-gear__gear.md: partial-evidence-promotion-experiment-plan.md; a plan, unmeasured

## History
- 2026-11-18 b153: created from the Gear repo study
