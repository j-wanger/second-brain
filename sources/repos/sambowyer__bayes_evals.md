---
repo: sambowyer__bayes_evals
url: https://github.com/sambowyer/bayes_evals
commit: b9711844e00e9664258de321966ecd258a7273d6
studied: 2026-11-16
files_read: [README.md, src/bayes_evals/bayes_evals.py]
---
A small library implementing Bayesian error bars and model comparisons for binary-scored LLM evals, accompanying an ICML 2025 position paper against CLT-based intervals on small eval sets.

## Items

### 1. idea: Do not use CLT-based (normal-approximation) error bars on LLM evals with fewer than a few hundred questions; use Bayesian credible intervals instead.
file: `README.md`
> Implementing the methods from the ICML 2025 spotlight paper "[Position: Don't use the CLT in LLM evals with fewer than a few hundred datapoints](https://arxiv.org/abs/2503.01747)".

### 2. technique: Per-model accuracy interval from a Beta-Bernoulli posterior with a uniform Beta(1, 1) prior, reported as the 1 - alpha credible interval (alpha default 0.05).
file: `src/bayes_evals/bayes_evals.py`
> def independent_intervals(df, alpha=0.05, prior=(1, 1)):
file: `src/bayes_evals/bayes_evals.py`
>     posterior = stats.beta(data.sum(-1) + prior[0], data.shape[-1] - data.sum(-1) + prior[1])
>     interval = np.column_stack(posterior.interval(1 - alpha))

### 3. technique: Independent model comparison reports P(model A beats model B) as the fraction of 10_000 joint posterior samples where A's accuracy exceeds B's.
file: `src/bayes_evals/bayes_evals.py`
> def independent_comparisons(df, num_samples=10_000, prior=(1, 1)):
file: `src/bayes_evals/bayes_evals.py`
>     comparison_matrix = (posterior_samples[:, :, None] > posterior_samples[:, None, :]).mean(0)

### 4. technique: Paired comparison (same questions to both models) uses the 2x2 correct/incorrect contingency table and importance sampling under a bivariate-Gaussian latent model with correlation prior 2*Beta(4,2)-1, exploiting per-question correlation.
file: `src/bayes_evals/bayes_evals.py`
>     S = (data_A * data_B).sum(-1)             # S = A correct,   B correct
>     T = (data_A * (1 - data_B)).sum(-1)       # T = A correct,   B incorrect
>     U = ((1 - data_A) * data_B).sum(-1)       # U = A incorrect, B correct
>     V = ((1 - data_A) * (1 - data_B)).sum(-1) # V = A incorrect, B incorrect
file: `src/bayes_evals/bayes_evals.py`
>     rhos = 2*np.random.beta(4,2, size=(M*(M-1), num_samples)) - 1
