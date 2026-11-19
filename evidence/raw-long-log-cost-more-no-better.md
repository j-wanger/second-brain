---
name: Feeding the raw CI log cost several times more and scored no better
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
With newer models, hybrid, LLM-summary, grep and tail log reducers mostly overlapped at 95%; raw in long-context mode scored 0.6155 against the hybrid's 0.6620, intervals overlapping, at about 6.7x the cost.

## Sources
- notes/items/arxiv-org-abs-2605-28876.md: LogDx-CI October follow-up with three newer models; it says not to declare a winner; only raw and RTK clearly lose
- sources/repos/eyuansu62__LogDx.md: repo v1.3 study, marked subject to human review; native raw beat compatibility raw (0.3513) only through 14 newly accepted cases; context size not isolated from other serving changes

## History
- 2026-11-17 b84: created from LogDx-CI
- 2026-11-17 b124: Sources line from the LogDx repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
