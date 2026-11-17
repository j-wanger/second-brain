---
name: The compaction prompt keeping most details did not keep most repairs
kind: finding
attached_to:
  - {to: compaction-carries-the-next-action, as: evidence+}
---
A nine-section compaction prompt retained the most recurring details (15.0%) but did not preserve the most repairs; detail retention and task preservation were measured on different datasets.

## Sources
- notes/items/arxiv-org-abs-2610-31710.md: Compact-Bench; detail retention and task preservation measured on different datasets

## History
- 2026-11-16 b59: created from Compact-Bench
- 2026-11-16 f-b59: statement reworded (verifier b59, log 9119): the two measures used different datasets, so a per-case 'did not predict' relation was never tested
