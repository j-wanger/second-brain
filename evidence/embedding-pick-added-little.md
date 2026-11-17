---
name: The embedding pick added little over past-outcome strata
kind: finding
attached_to:
  - {to: subset-stratified-by-past-outcome, as: evidence+}
---
Picking by embedding centroid added only 3 to 11% over past-outcome grouping at 5 to 10% subsets (0.0422 to 0.0400 RMSE on framework change at 10%), and was 3.2% worse at 30% on framework change.

## Sources
- notes/items/arxiv-org-abs-2609-24928.md: embedding takes 7 to 300 hours and needs a leak scrub; the gain fades past 20% and on framework changes
- sources/repos/SAILResearch__swe-agent-subset-selection.md: replication package: 3-11% mean RMSE gain at 5% and 10%, narrowing at 20-30%; in single-setup reruns the centroid pick was 24.9% worse than outcome strata at 5%; only 7 of 128 printed non-centroid Table 6 cells reproduce

## History
- 2026-11-17 b77: created from the subset selection paper
- 2026-11-17 b103: Sources line from the subset-selection replication package
- 2026-11-17 f-b103: SAILResearch Sources line says 'non-centroid' Table 6 cells, as the source does (verifier b103, log 14909)
