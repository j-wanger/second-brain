---
name: Stopping when a peeked interval was narrow broke its coverage
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
An earlier certified evaluation method stopped labelling once its confidence interval was narrow enough, peeking each round; in a synthetic test it missed 16.1% of the time against a 5% target.

## Sources
- notes/items/icml-cc-virtual-2026-80000.md: Cer-Eval, as CELEUS reports it; synthetic test

## History
- 2026-11-17 b78: created from CELEUS
