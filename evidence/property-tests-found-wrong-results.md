---
name: Property tests found confirmed bugs that were mostly wrong results, not crashes
kind: finding
attached_to:
  - {to: checker-kind-follows-the-spec-form, as: evidence+}
---
Property-test writers filed 180 bug reports on ten programs: 109 confirmed (65 new, 23 fixed), 68 pending, 3 rejected; 156 of the 180 were wrong results rather than crashes, which only a property oracle could catch.

## Sources
- notes/items/arxiv-org-abs-2610-34487.md: RQ4

## History
- 2026-11-16 b56: created from the property-test writers study
- 2026-11-19 b168: moved from independent-verifier to checker-kind-follows-the-spec-form (promotion pass): wrong results only a property oracle could catch bear on the checker kind, not maker independence
