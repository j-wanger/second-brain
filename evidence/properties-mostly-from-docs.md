---
name: Most useful test properties came from documentation, not code
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Of 500 sampled property tests, documentation stated the property 78% of the time and code 14%; oracles were contracts 54%, metamorphic relations 21% and differential checks 19%.

## Sources
- notes/items/arxiv-org-abs-2610-34487.md: RQ3; model labelers with kappa 0.49 to 0.72

## History
- 2026-11-16 b56: created from the property-test writers study
