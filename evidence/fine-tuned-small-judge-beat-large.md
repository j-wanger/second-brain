---
name: A fine-tuned 4B judge beat a far larger judge on real requests, not on hard ones
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: mixed}
---
Scored by outcome, a fine-tuned 4B judge beat a far larger judge on held-out real requests (68.2 vs 54.7) but not on 112 hard authored ones (19.6 vs 52.3); escalating its unsure cases to the larger scored 20.0.

## Sources
- sources/repos/qybaihe__mu.md: docs/nebius.md; held-out requests from the authors' sessions plus constructed cases, scored once; the escalation result's interval spans -74.6 to 69.7

## History
- 2026-11-18 b151: created from the mu repo study
- 2026-11-18 x: attached both for and against small-model-for-narrow-helpers; now one mixed attachment (owner ruling: mixed type)
