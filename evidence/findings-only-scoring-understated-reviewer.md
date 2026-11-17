---
name: Findings-only scoring made a cautious reviewer look far worse
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Benchmarking a cross-model review peer on reversed bug fixes, scoring findings only showed one arm at 50% where true detection was 79%, since it flagged unprovable bugs instead of asserting them; the mean overstated savings ~2x against the median.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: blind judge from another model family, 3-vote majority; n per cell not stated; the 50% vs 79% figure given as an example

## History
- 2026-11-17 f-b93: created (verifier b93, missed items): two measured scoring-instrument results were kept only as limits on review-peer-effort-tier-cost, a cost finding, so check-the-scoring-instrument never got them
