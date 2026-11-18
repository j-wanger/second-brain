---
name: A fixed 2xSE gate promoted a candidate against itself 7% of the time
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
  - {to: regularize-search-moves, as: evidence+}
---
In an A-A null run, a candidate compared with itself was promoted in 70 of 1000 trials (7%) at 2 tasks under a fixed 2xSE threshold, since the paired standard error has tasks minus 1 degrees of freedom.

## Sources
- sources/repos/twaldin__hone.md: promotion.ts comment on run m0-noise; one recorded run at 2 tasks; no false-promotion rate is stated for the t-threshold replacement

## History
- 2026-11-18 b161: created from the hone repo note
- 2026-11-18 f-b161: also attached evidence+ to regularize-search-moves (verifier b161, log 21361): this A-A null measured the promotion gate of pre-registered-interval-promotion-gate, that idea's technique; small-gaps-need-intervals kept
