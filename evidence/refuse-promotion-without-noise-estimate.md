---
name: Refuse promotion when no noise estimate exists
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Promote a child only if its gain beats a calibrated noise envelope; with no calibration, refuse. A gain between the floor and the envelope is labelled indeterminate, not a win.

## Sources
- notes/items/gh-twaldin-hone.md: hone schema/src/promotion.ts assessPromotion; read, not run

## History
- 2026-11-16 b24: created from hone
