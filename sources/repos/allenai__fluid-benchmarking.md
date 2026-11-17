---
repo: allenai__fluid-benchmarking
url: https://github.com/allenai/fluid-benchmarking
commit: d704b147489dc6b80051b1646561979cf7468f0a
studied: 2026-11-16
files_read: [README.md, fluid_benchmarking/evaluation.py, fluid_benchmarking/engine.py, fluid_benchmarking/estimators.py, fluid_benchmarking/irt_utils.py, fluid_benchmarking/config.py, scripts/run_experiments.py, irt/fit_irt_model.py, notebooks/demo.ipynb]
---
Code for "Fluid Language Model Benchmarking" (COLM 2025): adaptive LM evaluation that uses a fitted 2PL item response theory (IRT) model to pick which benchmark items to give a model and scores it by latent ability, not accuracy. The repo holds the method and the raw experiment outputs but states none of the paper's results in text.

## Items

### 1. technique: Adaptive evaluation picks each next benchmark item by maximum Fisher information at the current ability estimate, re-estimating ability (MAP, normal prior) after every answer and stopping at n_max items; unadministered items stay NaN and are ignored.
file: `fluid_benchmarking/engine.py`
> At each step, select the unused item that maximizes Fisher information at the
>     current ability estimate, record its binary response from ``lm_responses``,
>     and update the ability using the provided estimator (MAP or MLE). Unseen items
>     remain NaN in the running response vector so the estimator ignores them.
file: `fluid_benchmarking/irt_utils.py`
> return (D ** 2) * (a ** 2) * (P * (1.0 - P))

### 2. technique: Score a model by IRT latent ability (2PL item discrimination and difficulty fitted on many models' responses) rather than mean accuracy, so the same estimate works on any item subset; compared against random item subsets of many sizes.
file: `fluid_benchmarking/estimators.py`
> # Filter out NaN responses (items not administered)
>     mask = ~np.isnan(lm_responses)
file: `fluid_benchmarking/config.py`
> N_SAMPLES_LIST = (
>     list(range(1, 10)) + 
>     list(range(10, 100, 10)) + 
>     list(range(100, 600, 100))
> )
file: `fluid_benchmarking/config.py`
> METHODS = [
>     "full_accuracy",
>     "full_ability",
>     "random_accuracy",
>     "random_ability",
>     "fluid_benchmarking",
> ]

### 3. technique: The adaptive test's starting ability is a population prior: the mean IRT ability of Open LLM Leaderboard models on that benchmark.
file: `scripts/run_experiments.py`
> # Define start ability for fluid benchmarking (mean over LMs)
>         start_ability = float(
>             np.mean(list(open_llm_leaderboard_results[benchmark]["ability"].values()))
>         )
