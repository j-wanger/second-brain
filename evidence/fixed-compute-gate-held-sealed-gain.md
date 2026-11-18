---
name: A fixed-compute rule rejected one gain; a parity candidate held on the sealed holdout
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
Under a fixed-compute rule, a candidate raising validation q from 0.8453 to 0.8599 was rejected at 1.0543x baseline runtime against a 1.05x limit. A parity candidate (0.9677x) raised validation by 0.0146 and the sealed holdout from 0.7733 to 0.7899.

## Sources
- sources/repos/twaldin__hone.md: README; one capsule (Leduc CFR+ solver), one machine and one model route; the holdout was opened once after selection; not independently reproduced

## History
- 2026-11-18 b161: created from the hone repo note
