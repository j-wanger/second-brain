---
name: Merging finder passes bought a few bugs for double the noise
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: mixed}
---
Merging several finder passes raised found bugs from 72 to 84 of 136, but false positives from 170 to 328, so precision fell from 30% to 20%.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: 136 labelled bugs from five repositories; the passes share one finder design, and heavy mode shipped only as opt-in

## History
- 2026-11-16 b39: created from the Kodus recall post
- 2026-11-18 x: attached both for and against union-of-checkers-catches-more; now one mixed attachment (owner ruling: mixed type)
