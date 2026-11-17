---
repo: rohithreddybc__agentstats
url: https://github.com/rohithreddybc/agentstats
commit: aab779cbad94bbae90625f4cbbbdf9b77344b83d
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, src/agentstats/bootstrap.py, src/agentstats/quantities.py, src/agentstats/compare.py, src/agentstats/ranking.py]
---
A Python library for the statistics of LLM agent benchmark results: rerun noise, variance components, how many runs per task a claimed gap needs, and whether a ranking survives resampling. The accompanying paper's measurements are not in the repo.

## Items

### 1. idea: Every agent-benchmark uncertainty estimate should state its estimand: fixed task set (only runs random) versus task population (tasks and runs random); they need different resampling schemes.
file: `README.md`
> - `fixed_tasks`: uncertainty of the score on *this* benchmark's task set; only runs are random.
file: `README.md`
> - `task_population`: uncertainty about the population the tasks were drawn from; tasks and
>   runs are both random (default). `scheme="cluster"` (default) resamples tasks and keeps each
>   task's runs, so run noise is counted once; `scheme="two_level"` also resamples runs within
>   tasks and is conservative (run noise counted twice).

### 2. technique: Fixed-task bootstrap resamples centred residuals within each (system, task) cell inflated by sqrt(R_c/(R_c-1)), removing plain run resampling's variance deficit; warns when over 10% of cells have one run.
file: `src/agentstats/bootstrap.py`
> ``fixed_tasks`` resamples, within each (system, task) cell with ``R_c`` runs, the centred
> residuals and inflates them by ``sqrt(R_c / (R_c - 1))`` (Davison & Hinkley 1997, sec. 3.3):
> ``score* = cell_mean + sqrt(R_c/(R_c-1)) * (resampled_score - cell_mean)``.  This removes the
> ``(R_c - 1)/R_c`` variance deficit of plain resampling.  Cells with ``R_c = 1`` contribute zero
> variance (a warning is issued when more than 10% of cells have a single run).

### 3. technique: runs_needed returns the smallest runs-per-task whose design MDE at alpha 0.05 and power 0.8 is at most the gap; the reversal criterion is weaker (multiplier 2.80 vs 1.645, about 2.9 times fewer runs); under task_population more runs may never suffice.
file: `src/agentstats/quantities.py`
>     The reversal criterion is the weaker one: at ``alpha = 0.05``, ``power = 0.8`` the power
>     multiplier is 2.80 against 1.645 for ``risk = 0.05``, so ``n_r`` (power) is about 2.9 times
>     ``n_r_rev``.  ``risk`` is ignored by the power criterion, ``alpha`` and ``power`` by the
file: `src/agentstats/quantities.py`
>       ``sigma2_delta_task`` (the variance across tasks of the true per-task difference).  If
>       ``n_t d^2 / z^2 <= sigma2_delta_task`` no number of runs suffices: ``determinable`` is
>       False and ``n_r`` is ``None`` (more tasks are needed, not more runs).

### 4. technique: Claim verdicts come from the p-value only (clear p < 0.005, marginal, not distinguishable p >= alpha); the MDE is reported as a design property, and "underpowered" verdicts were removed as the post-hoc power fallacy.
file: `src/agentstats/compare.py`
>     * ``"clear"``: ``p < clear_alpha`` (default 0.005);
>     * ``"marginal"``: ``clear_alpha <= p < alpha``;
>     * ``"not distinguishable"``: ``p >= alpha``.
>
>     There is no "underpowered" verdict: classifying a result by its observed effect against the
>     MDE is the post-hoc power fallacy (observed power is a function of ``p``).  Compare the
>     reported gap with ``mde`` as a statement about the design, not about the result.

### 5. technique: Rerun agreement ranks two disjoint run sets against each other; bootstrapping against the full-data ranking is biased upward (identical systems give tau about 0.5, not 0).
file: `README.md`
> - `rank_stability(df)` bootstraps and compares each replicate ranking with the *full-data*
>   ranking. That reference is itself noisy, so its tau is **biased upward** (identical systems give
>   about 0.5, not 0). Use it for P(rank = r) and pairwise-flip probabilities, not as rerun agreement.
file: `src/agentstats/ranking.py`
>     """Two disjoint random sets of ``n_runs`` runs per cell -> cell means ``(b, P, T)`` each.
