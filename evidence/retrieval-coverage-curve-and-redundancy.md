---
name: Score retrieval over a run by its coverage curve and re-reading
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
  - {to: score-process-from-the-log, as: technique}
---
Over a run's steps, score retrieval by AUC-coverage, the mean cumulative recall of gold context, so early finds score higher, and by redundancy, 1 minus the union read divided by the sum of per-step reads.

## Sources
- notes/items/arxiv-org-abs-2602-05892.md: ContextBench contextbench/metrics/compute.py, on merged line or byte intervals
- sources/repos/EuniAI__ContextBench.md: contextbench/metrics/compute.py; computed at file, symbol, span and line granularity

## History
- 2026-11-17 b80: created from ContextBench
- 2026-11-17 b92: Sources line from the ContextBench repo study
