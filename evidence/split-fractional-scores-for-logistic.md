---
name: Split fractional scores into weighted 0s and 1s for a binary fit
kind: technique
attached_to:
  - {to: success-decays-with-horizon, as: technique}
---
To fit success against task length with a binary logistic when some runs score fractionally, split each fractional run into a weighted 0 and a weighted 1 that keep its total weight and weighted mean.

## Sources
- sources/repos/METR__eval-analysis-public.md: METR's time-horizon fitting code; a scoring choice, unmeasured

## History
- 2026-11-17 b98: created from the METR eval-analysis-public repo study
