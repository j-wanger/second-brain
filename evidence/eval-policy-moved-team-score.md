---
name: Eval policy alone moved team scores
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
One run scored 0/10 pairs, mostly from mechanical losses: agents did the work and never got it counted. Re-evaluating with a lead-alone fallback moved two frameworks from 2/10 to 5/10 with no rerun.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md and docs/BENCHMARK_RESULTS.md; 10-pair subsets, single runs; the jump comes from changing what is counted

## History
- 2026-11-17 b120: created from the CooperBench repo study
