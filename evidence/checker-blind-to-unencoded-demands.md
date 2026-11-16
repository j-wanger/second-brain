---
name: A deterministic checker passed a demand its ground truth never encoded
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
---
An agent dropped a requested brand in all 5 runs while the deterministic checker scored 1.00, since ground truth lacked it; only the judge caught it. In 7 of 10 scenarios no deterministic path read a stated constraint.

## Sources
- notes/items/neurips-cc-virtual-2026-172912.md: 7 of those 9 constraints had no catalog field at all

## History
- 2026-11-16 b12: created from the persistent constraint compliance audit
