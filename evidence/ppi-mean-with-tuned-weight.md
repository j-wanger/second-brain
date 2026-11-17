---
name: Prediction mean plus a gold-set rectifier, weighted so a weak judge cannot hurt
kind: technique
attached_to:
  - {to: surrogate-scores-cut-eval-labels, as: technique}
---
Estimate the mean as the prediction mean on unlabelled items plus the mean of gold minus prediction on the gold set; the standard error adds both variances. Fit a weight in [0,1] on the predictions; 0 gives the gold-only interval.

## Sources
- notes/items/arxiv-org-abs-2301-09633.md: ppi_py ppi_mean_ci, about 20 lines of numpy; the fitted weight is PPI++ (arXiv 2311.01453)
- sources/repos/aangelopoulos__ppi_py.md: ppi.py rectified mean with lam; lam estimated from data and clipped to [0, 1]

## History
- 2026-11-17 b78: created from prediction-powered inference
- 2026-11-17 b110: Sources line from ppi_py repo study
