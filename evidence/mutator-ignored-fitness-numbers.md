---
name: A model mutator ignored raw fitness numbers shown to it
kind: finding
attached_to:
  - {to: mutation-reads-the-population, as: evidence-}
---
Shown raw fitness numbers beside population entries, the model mutator did not use them and just copied entries, so the authors hid the scores.

## Sources
- notes/items/arxiv-org-abs-2309-16797.md: Promptbreeder Sec. 3.2.2; observed, no rate given

## History
- 2026-11-16 b29: created from Promptbreeder
