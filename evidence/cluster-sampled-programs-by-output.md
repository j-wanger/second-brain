---
name: Cluster sampled programs by output to flag an ambiguous spec
kind: technique
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: technique}
---
Sample N=20 programs from the description, run all on generated inputs, group identical outputs into clusters; flag the description when normalised entropy over cluster sizes is above 0 or example consistency is below 1.

## Sources
- notes/items/arxiv-org-abs-2505-07270.md: SpecFix specfix_detect, differential_tester, calculate_entropy
- notes/items/gh-msv-lab-specfix.md: the artifact repo's evaluator, tester and cluster modules; fixed thresholds suit tiny functions, and output tuples are brittle to formatting
- sources/repos/msv-lab__SpecFix.md: main.py default sample size 20, cluster.py calculate_entropy, evaluator.py flag test

## History
- 2026-11-16 b26: created from SpecFix
- 2026-11-16 b46: Sources line from the SpecFix repo
- 2026-11-18 b143: Sources line from the SpecFix repo study
