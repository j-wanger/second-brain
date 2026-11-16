---
name: A two-standard-error gate let a 15-point drop pass
kind: finding
attached_to:
  - {to: small-n-needs-exact-intervals, as: evidence+}
---
A skill-edit gate failing only on a drop over 2 standard errors let a fall from 90% to 75% pass at 36 runs; a significance test cannot show an edit is not worse, as a non-inferiority test can.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: issue #22 point 4; the code still uses b - a > 2*se

## History
- 2026-11-16 b37: created from skill-diet
