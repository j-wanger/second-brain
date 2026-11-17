---
repo: mohsenhariri__scorio
url: https://github.com/mohsenhariri/scorio
commit: 7278f677c30396d99a0454bcbb08f5a9a53c4efb
studied: 2026-11-16
files_read: [README.md, AGENTS.md, scorio/eval/README.md, scorio/eval/bayes.py, scorio/aggregate/README.md, scorio/aggregate/online.py, scorio/sinf/__init__.py, js/scorio/docs/sequential-inference.md, js/scorio/docs/tailpass.md, notebooks/datasets/README.md, notebooks/datasets/stats.md]
---
Scorio is a Python/Julia/TypeScript statistics library for evaluating, ranking and aggregating LLM outputs under repeated sampling (test-time scaling), backing the authors' Bayes@N, ranking and test-time-scaling papers. The repo holds methods and datasets, not the papers' measured results.

## Items

### 1. technique: Score repeated-trial evals with a closed-form Bayesian posterior (Dirichlet +1 prior over rubric categories, optional prior outcomes R0) that returns mean and sigma, instead of a bare pass@k
file: `scorio/eval/bayes.py`
> For each question :math:`\alpha` and class :math:`k`, Bayes@N forms counts
> from :math:`R` and :math:`R^0`, adds Dirichlet plus one pseudo-counts, and
> computes closed-form posterior moments ``mu`` and ``sigma``.

### 2. technique: Sequential evaluation: stop running trials once the interval half-width at confidence 0.95 is below a target such as 0.05, or once the leading model's lower bound clears every competitor's upper bound; otherwise sample the closest competitor next
file: `scorio/sinf/__init__.py`
>     - ``ci_overlap``: the leader stops only if its lower interval bound is
>       above every competitor upper bound at the chosen confidence.
file: `js/scorio/docs/sequential-inference.md`
> console.log(shouldStop(std, { confidence: 0.95, maxHalfWidth: 0.05 }));
file: `js/scorio/docs/sequential-inference.md`
> `suggestNextAllocation` returns the leader and the competitor with the smallest
> separation under the same method.

### 3. technique: Adaptive-consistency stopping for self-consistency sampling: after each sample, stop when the Beta posterior probability that the top answer beats the runner-up reaches 0.95, so easy questions use few samples
file: `scorio/aggregate/online.py`
>     Self-consistency draws a fixed number of samples; Adaptive-Consistency stops
>     early, after each new sample, as soon as the currently leading answer is
>     *statistically* unlikely to be overtaken.
file: `scorio/aggregate/online.py`
>         threshold: Posterior-probability threshold :math:`C \in (0, 1)` to stop
>             (default ``0.95``); higher samples more before stopping.

### 4. technique: Report repeated-sampling success as a profile over thresholds (discovery = at least one success, stability = all k succeed) rather than one scalar, and make the scalar utility an explicit weighting choice
file: `js/scorio/docs/tailpass.md`
> TailPass returns a vector of threshold probabilities. It has no default scalar
> score. For binary outcomes at budget `k`, the default thresholds are
> `1/k, 2/k, …, 1`: the first component describes discovering at least one
> success, and the last describes succeeding on every trial.

### 5. instance: Answer selection (voting, best-of-N) is kept separate from accuracy estimation; selectors never report accuracy, and ranking methods raise instead of returning a degenerate estimate (unmeasured)
file: `scorio/aggregate/README.md`
> - Selection rules do not estimate accuracy. Evaluate correctness with
>   `scorio.eval`, such as `eval.avg`, `eval.bayes`, or their interval variants.
file: `AGENTS.md`
> Many of these methods raise rather than return a degenerate estimate (e.g. non-existent MLE under separated data, unproven MILP optimum)
