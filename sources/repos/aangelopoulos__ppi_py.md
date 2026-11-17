---
repo: aangelopoulos__ppi_py
url: https://github.com/aangelopoulos/ppi_py
commit: 3d1f0c668444907b39bd045cb9dd38e479ce7dd6
studied: 2026-11-16
files_read: [README.md, examples/README.md, ppi_py/ppi.py, ppi_py/ppi_power_analysis.py]
---
ppi_py implements prediction-powered inference: statistically valid estimates and confidence intervals that combine a small gold-labeled set with many model predictions, which applies directly to evaluating agents with an LLM judge plus a few human labels.

## Items

### 1. idea: Model predictions (e.g. an LLM judge's grades) on a large unlabeled set can be combined with a small gold-labeled set to get tighter yet still valid confidence intervals, as long as the model's error is measured on the gold set.
file: `README.md`
> Given a small amount of data with gold-standard labels and a large amount of unlabeled data, prediction-powered inference allows for the estimation of population parameters, such as the mean outcome, median outcome, linear and logistic regression coefficients.
file: `README.md`
> Prediction-powered inference can be used both to produce better point estimates of these quantities as well as tighter confidence intervals and more powerful p-values.

### 2. technique: Rectified mean: average of predictions on unlabeled data plus the average gold-minus-prediction residual on labeled data, with predictions scaled by a power-tuning weight lam.
file: `ppi_py/ppi.py`
> return (w_unlabeled * lam * Yhat_unlabeled).mean(axis=0) + (
file: `ppi_py/ppi.py`
> w * (Y - lam * Yhat)
file: `ppi_py/ppi.py`
> ).mean(axis=0).squeeze()

### 3. technique: Power tuning estimates lam from data and clips it to [0, 1], so lam=0 falls back to the classical estimate when predictions are uninformative and lam=1 is plain PPI.
file: `ppi_py/ppi.py`
> lam (float, optional): Power-tuning parameter (see `[ADZ23] <https://arxiv.org/abs/2311.01453>`__). The default value `None` will estimate the optimal value from data. Setting `lam=1` recovers PPI with no power tuning, and setting `lam=0` recovers the classical point estimate.
file: `ppi_py/ppi.py`
> if clip:
file: `ppi_py/ppi.py`
> lam = np.clip(lam, 0, 1)

### 4. technique: Budget planning: given costs per gold label, per prediction and per unlabeled point plus the label-prediction correlation, compute the most powerful (n, N) pair for a budget or the cheapest pair for a target effective sample size.
file: `ppi_py/ppi_power_analysis.py`
> Computes the optimal pair of sample sizes for PPI when the PPI correlation is known.
file: `ppi_py/ppi_power_analysis.py`
> cost_Y (float): Cost per gold-standard label.
file: `ppi_py/ppi_power_analysis.py`
> cost_Yhat (float): Cost per prediction.
file: `ppi_py/ppi_power_analysis.py`
> budget (float, optional): Total budget. Used to compute the most powerful pair given the budget.
file: `ppi_py/ppi_power_analysis.py`
> effective_n (int, optional): Effective sample size. Used to compute the cheapest pair.
