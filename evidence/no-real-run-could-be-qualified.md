---
name: No archived real CI run could be qualified for want of a recorded source revision
kind: finding
attached_to:
  - {to: required-set-from-pinned-source, as: evidence-}
---
None of 160 real archived CI runs could be qualified by the omission-safe gate, because no run's source revision was independently recorded; its two implementations first disagreed on 5 of 160.

## Sources
- notes/items/arxiv-org-abs-2610-39241.md: path filters not covered; the disagreement was a success passed on while its guard was unknown

## History
- 2026-11-16 b43: created from Omission-Safe Conditional Contracts
