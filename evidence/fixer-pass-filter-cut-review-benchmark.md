---
name: Requiring one fixer agent to pass cut a review benchmark by nearly half
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence+}
---
Building a review benchmark kept 184 of 671 instances: 410 survived a model comment filter, 339 got a verified fail-to-pass test, and only 184 were resolved by the fixer agent later used to score tools.

## Sources
- sources/repos/c-CRAB-Benchmark__dataset.md: README stage table; one pipeline run, models per stage not given; whether the fixer filter biases tool scores is untested

## History
- 2026-11-17 b117: created from the c-CRAB dataset repo
- 2026-11-17 f-b117: moved from label-independent-of-compared-systems to check-the-scoring-instrument, selection effect marked untested (verifier b117: the filtering fixer is the scoring instrument, not a compared tool)
- 2026-11-19 b169: moved from check-the-scoring-instrument to label-independent-of-compared-systems (consolidation): the benchmark kept only instances the fixer agent later used for scoring could resolve, so its labels depend on that system
