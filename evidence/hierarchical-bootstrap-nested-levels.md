---
name: Bootstrap each level of a nested task set in turn
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
When tasks come in families, resample families with replacement, then tasks within each sampled family, then runs within each task, and assert each level nests in the one above; a bootstrap over runs alone gives a falsely tight interval.

## Sources
- notes/items/gh-metr-eval-analysis-public.md: METR's bootstrap.py, 1,000 iterations; the falsely tight interval is the authors' stated motive, not measured here
- notes/items/arxiv-org-abs-2503-14499.md: the METR time horizon paper resamples families, then tasks, then runs, asserting each level nests
- sources/repos/METR__eval-analysis-public.md: second study of the repo: n_bootstrap 1_000, refitting the logistic on each resample

## History
- 2026-11-17 b68: created from METR eval-analysis-public; clustered-standard-errors had no room for another counted Sources line, and this is the resampling form of the same concern
- 2026-11-17 b79: Sources line added from the METR time horizon paper
- 2026-11-17 b98: Sources line from a second METR eval-analysis-public study
