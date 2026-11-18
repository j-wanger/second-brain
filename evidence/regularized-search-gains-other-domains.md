---
name: Regularized harness search also gained in workspace and engineering domains
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
With Claude Opus 4.8 frozen, regularized search raised Harvey LAB held-out 86.9 to 89.2, and out of distribution JobBench 36.0 to 40.7, GDPval 48.8 to 52.3, APEX-Agents 34.2 to 37.9 and Frontier-Eng 17.7 to 22.0.

## Sources
- sources/repos/google-research__rrsi.md: README table, numbers from the paper; one evolved harness per instance, no repeats or intervals; Harvey LAB scored by a model judge

## History
- 2026-11-17 b129: created from the RRSI repo study
