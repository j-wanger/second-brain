---
repo: google-research__rliable
url: https://github.com/google-research/rliable
commit: 3ccd9f4dea577a04d3d2b557f259aac08badbd81
studied: 2026-11-16
files_read: [README.md, rliable/metrics.py, rliable/library.py, deep_rl_precipice_colab.ipynb]
---
A small Python library (companion to the NeurIPS 2021 "Statistical Precipice" paper) for reporting benchmark results from a handful of runs per task with interval estimates and robust aggregates; it applies directly to judging agents on multi-task evals with few seeds.

## Items

### 1. idea: With few runs per task, report interval estimates and a robust aggregate (IQM) instead of point-estimate mean or median, which outlier tasks dominate or which needs many runs to show improvements.
file: `README.md`
> | Uncertainty in aggregate performance | **Point estimates**: <ul> <li> Ignore statistical uncertainty </li> <li> Hinder *results reproducibility* </li></ul> | Interval estimates using **stratified bootstrap confidence intervals** (CIs) |
file: `README.md`
> |Aggregate metrics for summarizing benchmark performance | **Mean**:  <ul><li> Often dominated by performance on outlier tasks </li></ul> &nbsp; **Median**: <ul> <li> Statistically inefficient (requires a large number of runs to claim improvements) </li>  <li> Poor indicator of overall performance: 0 scores on nearly half the tasks doesn't change it </li> </ul>| **Interquartile Mean (IQM)** across all runs: <ul> <li> Performance on middle 50% of combined runs </li> <li> Robust to outlier scores but more statistically efficient than median </li> </ul> To show other aspects of performance gains, report *Probability of improvement* and *Optimality gap* |

### 2. technique: IQM is a 25% trimmed mean pooled over the whole runs-by-tasks score matrix (not over per-task means), so every run counts.
file: `rliable/metrics.py`
> def aggregate_iqm(scores: np.ndarray):
>   """Computes the interquartile mean across runs and tasks.
>
>   Args:
>     scores: A matrix of size (`num_runs` x `num_tasks`) where scores[n][m]
>       represent the score on run `n` of task `m`.
>   Returns:
>     IQM (25% trimmed mean) of scores.
>   """
>   return scipy.stats.trim_mean(scores, proportiontocut=0.25, axis=None)

### 3. technique: Stratified bootstrap resamples runs with replacement within each task (default 50000 reps, 0.95 CI); an optional task bootstrap also resamples tasks to show sensitivity to which tasks were chosen.
file: `rliable/library.py`
>       task_bootstrap: Whether to perform bootstrapping (a) over runs or (b) over
>         both runs and tasks. Defaults to False which corresponds to (a). (a)
>         captures the statistical uncertainty in the aggregate performance if the
>         experiment is repeated using a different set of runs (e.g., changing
>         seeds) on the same set of tasks. (b) captures the sensitivity of the
>         aggregate performance to a given task and provides the performance
>         estimate if we had used a larger unknown population of tasks.
file: `rliable/library.py`
>     indices = np.random.choice(self._num_items, self._args_shape, replace=True)
>     if self._task_bootstrap:
>       task_indices = np.random.choice(
>           self._num_tasks, self._strata_indices[0].shape, replace=True)
file: `rliable/library.py`
>     reps: int = 50000,
>     confidence_interval_size: Float = 0.95,

### 4. technique: Probability of improvement of X over Y is the Mann-Whitney U statistic per task normalized by num_runs_x*num_runs_y (identical scores give 0.5), averaged across tasks.
file: `rliable/metrics.py`
>     if np.array_equal(scores_x[:, task], scores_y[:, task]):
>       task_improvement_prob = 0.5
>     else:
>       task_improvement_prob, _ = scipy.stats.mannwhitneyu(
>           scores_x[:, task], scores_y[:, task], alternative='greater')
>       task_improvement_prob /= (num_runs_x * num_runs_y)
>     task_improvement_probabilities.append(task_improvement_prob)
>   return np.mean(task_improvement_probabilities)

### 5. technique: Optimality gap clips scores at a target threshold gamma and reports how far the mean falls short, so exceeding the target on easy tasks cannot hide failures elsewhere; performance profiles give the fraction of runs scoring above each threshold tau.
file: `rliable/metrics.py`
>   return gamma - np.mean(np.minimum(scores, gamma))
file: `rliable/library.py`
> def run_score_deviation(scores: np.ndarray, tau: Float) -> Float:
>   """Evaluates how many `scores` are above `tau` averaged across all runs."""
>   return np.mean(scores > tau)
