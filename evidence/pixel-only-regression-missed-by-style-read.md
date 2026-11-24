---
name: A pixel-only regression was caught by a screenshot diff and missed by a computed-style check
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
A page-wide hue-rotate filter changed 21,393 pixels (2.3%) while every computed style read stayed identical: a screenshot diff caught it, the always-on computed-style check missed it, and an opt-in visual diff caught it.

## Sources
- sources/repos/reticlehq__reticle.md: bench/SCORECARD.md, a loss the authors measured on their own tool; one constructed regression, no model in the loop; the same docs report screenshots blind to 3 of 8 other regressions

## History
- 2026-11-23 b179: created from Reticle note item 42 (measurement lens)
