---
name: Cluster sampled programs by output to flag an ambiguous spec
kind: technique
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: technique}
---
Sample N=20 programs from the description, run all on generated inputs, group identical outputs into clusters; flag the description when normalised entropy over cluster sizes is above 0 or example consistency is below 1.

## Sources
- notes/items/arxiv-org-abs-2505-07270.md: SpecFix specfix_detect, differential_tester, calculate_entropy

## History
- 2026-11-16 b26: created from SpecFix
