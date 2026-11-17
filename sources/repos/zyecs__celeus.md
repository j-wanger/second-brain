---
repo: zyecs__celeus
url: https://github.com/zyecs/celeus
commit: 9c5e203e938543240e7c7023a38c62acc14346ee
studied: 2026-11-16
files_read: [README.md, configs/paper_experiment.yaml, src/save/core/estimator.py, src/save/core/confidence.py, src/save/runner.py, src/save/acquisition/residual_magnitude.py, src/save/acquisition/surrogate_entropy.py, src/save/surrogate.py]
---
CELEUS (package `save`) is the reference code for a workshop paper on label-efficient, statistically certified evaluation of a large LLM: a smaller surrogate model's scores stand in for unlabeled items, labels are drawn adaptively, and an anytime-valid confidence sequence decides when enough labels have been bought. The repo ships no results (pool data and outputs are not included), so it yields techniques but no findings.

## Items

### 1. technique: Estimate a target LLM's risk from a few labels plus a cheap surrogate: surrogate mean over the pool, plus the average labeled residual (loss minus surrogate score), plus an importance-weighted correction for the newest item.
file: `src/save/core/estimator.py`
> SAVE AIPW estimator.
> 
> Implements Draft Eq. (1):
>   R_hat_k = surrogate_mean + sum_past_residuals/N_k + (L_t - s_t)/(N_k * q_t)
file: `configs/paper_experiment.yaml`
> pairs_strong:
>   - { surrogate: deepseek_67b, target: llama3_70b }
>   - { surrogate: qwen25_72b,  target: llama3_70b }

### 2. technique: Evaluation with an anytime-valid stop: an e-value confidence sequence is updated after each labeling round and labeling stops once its width is at most epsilon (0.05, alpha 0.05), so peeking does not void the guarantee.
file: `src/save/runner.py`
>             6. STOP: break if the population-corrected width `pop_w` is at most `epsilon`
file: `configs/paper_experiment.yaml`
> protocol:
>   epsilon: 0.05
>   alpha: 0.05
file: `src/save/runner.py`
>             # Fixed-horizon mode MUST run to T_max — CI valid only at t=T.

### 3. technique: Spend labels where the surrogate is likely wrong: sample items in proportion to an estimated residual magnitude, with a floor of beta_min/N_k (beta_min 0.05 by default) so every item keeps nonzero probability and weights stay bounded.
file: `src/save/acquisition/residual_magnitude.py`
>     q_t(j) = alpha + (1 - N_rem*alpha) * |ell_proxy(j) - hat_ell(j)|
>                                          / sum_s |ell_proxy(s) - hat_ell(s)|
> 
> with alpha = beta_min / N_k, and a uniform fallback when the residuals
file: `src/save/acquisition/residual_magnitude.py`
>     def __init__(self, beta_min: float = 0.05) -> None:

### 4. technique: Surrogate-quality ablation by degrading the surrogate's scores with uniform noise at a mixing weight gamma, to test how the estimator behaves as the cheap judge gets worse.
file: `src/save/surrogate.py`
>     s_hat^(gamma) = gamma * s_hat + (1 - gamma) * U(0, 1)
