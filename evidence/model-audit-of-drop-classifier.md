---
name: A model audit agreed with 49 of 50 classifier drops
kind: finding
attached_to:
  - {to: evaluate-some-of-what-the-filter-skips, as: evidence+}
---
An audit of the classifier that labels dropped scanner candidates agreed with 49 of 50 drops drawn at random from 240 (pass bar 43); the one disagreement was a rule false positive ruled low-value.

## Sources
- sources/repos/openqodex__openqodex.md: benchmark/review-queue drop audit; planted cases only, ruled by a model the maintainer delegated to, not by a human; counted by hand

## History
- 2026-11-18 b147: created from the OpenQodex repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to evaluate-some-of-what-the-filter-skips (consolidation): random audit of dropped candidates evaluates a share of what the filter skips
