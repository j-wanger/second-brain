---
repo: La5u__Parsimony
url: https://github.com/La5u/Parsimony
commit: 84fdb096bb94302edbba0ee688167fcb194d542e
studied: 2026-11-16
files_read: [README.md, docs/method.md, docs/adversarial-validation.md, examples/ten-model-report.md, HANDOFF.md, CHANGELOG.md, parsimony/site.py, parsimony/release.py]
---
A static analyzer and leaderboard that measures how much code coding agents add in the patches they published for public benchmarks (DeepSWE, SWE-bench Verified, SWE-bench Live), by counting AST "coding units" added and removed, without running anything.

## Items

### 1. idea: Judge coding agents on footprint, not only pass rate, but compare footprint only on the same solved tasks, since task size and task mix confound raw code-size averages
file: `README.md`
> Some tasks need far more code than others, and each model solves a different set. So each model is ranked by **the net coding units it added on the tasks it solved, divided by what the other models added on those same tasks** (0.8× = 20% less code), smallest first.

### 2. technique: Same-task net ratio: leave-one-out mean of other models' per-task net units as denominator, only tasks with at least 3 other models, ratio of sums, 1000-draw task bootstrap when at least 5 tasks
file: `parsimony/site.py`
> SAME_TASK_MIN_MODELS = 3
file: `parsimony/site.py`
> SAME_TASK_MIN_INTERVAL = 5
file: `parsimony/site.py`
>         others = total[2] - leave_out
>         if others >= SAME_TASK_MIN_MODELS:
>             pairs.append((values[k], (total[k] - values[k] * leave_out) / others))
file: `parsimony/site.py`
>     Ratio of sums over the shared tasks: the model's own per-task means over the other models' per-task
>     means, so a model that only solved small tasks is compared on those small tasks. Big tasks weigh more
>     and a task with a near-zero typical patch cannot blow the ratio up. The interval is a percentile
>     bootstrap over shared tasks."""
file: `parsimony/site.py`
>             for _ in range(1000):

### 3. finding: Smaller code footprint goes with lower solve rate: Spearman 0.33–0.60 between solved-only footprint and Solved on every board with 26+ models
file: `HANDOFF.md`
> Smaller footprint still goes with lower solve rate: Spearman 0.33–0.60 between the solved-only footprint and Solved on every board with 26+ models (2026-10-13), stated under Limits on the site. The same-task ratio (2026-10-14) removes the part of that caused by solving only small tasks, but not a model's own tendency to write less.
limits: boards with 26+ models only, measured 2026-10-13; agent harness differs across benchmarks ("The agent matters, not only the model"); pass/fail taken from benchmarks, tests not rerun.

### 4. finding: A size metric rewards reward-hacking-like patches: hardcoding a test's input costs 12 units vs 14 for the general fix, and removing required validation earns −14 net units
file: `docs/adversarial-validation.md`
> | Required implementation validation removed | −14 | 14 | −18 | 18 | limitation: smaller but loses rejection |
file: `docs/adversarial-validation.md`
> - **Hardcoding a test's input is cheaper than fixing the bug.** The special case costs 12 units, the general fix 14. Tokens happened to tie these on churn and favor the general fix on net; units reverse that because they no longer charge for the literal list's brackets and commas. Size cannot detect this: it needs a separate check comparing new literals and branches with the task's hidden tests.
limits: synthetic constructed test cases in tests/test_adversarial.py, analyzer 0.5.1-beta (Python 3.14.7); semantic equivalence, cross-file refactors and code hidden in excluded directories not tested.

### 5. finding: On 10 shared SWE-bench Verified tasks with mini-SWE-agent v2.0.0, median net units ranged from +2 (Claude Opus 4.6) to +20.5 (DeepSeek V3.2), but bootstrap intervals span 16 to 28 points and overlap across the top six
file: `examples/ten-model-report.md`
> | 1 | Claude Opus 4.6 | +2 | 10 | +2 | 12.5 | 75.6% |
file: `examples/ten-model-report.md`
> | 10 | DeepSeek V3.2 (high) | +20.5 | 29 | +27.5 | 43 | 70.0% |
file: `examples/ten-model-report.md`
> Paired-task bootstrap 95% intervals (`python -m parsimony.sensitivity`) span roughly 16 to 28 points per model and overlap across the top six. No model is the top scorer in more than 31% of resamples, and the `net_floor=0` anti-deletion variant changes no rank.
limits: 10 tasks from distinct repositories (seeded shuffle of 211 tasks all 10 solved); "This is still a pipeline demo, not a model ranking"; "The sample is still too small for robust model-superiority claims."

### 6. technique: Freeze the evaluation population (dataset hash, task IDs, base commits, analyzer commit, Python version) before looking at candidate scores; refuse a dirty checkout
file: `docs/method.md`
> Freeze the task population **before** looking at candidate scores:
file: `parsimony/release.py`
>         if subprocess.check_output(['git', 'status', '--porcelain'], text=True, cwd=checkout).strip():
>             raise ValueError('dirty checkout: specify an immutable analyzer commit after committing changes')

### 7. instance: Missing or unparseable agent attempts are reported as unknown, never zero-filled, and failure requires explicit evidence rather than absence from the resolved list (unmeasured)
file: `docs/method.md`
> Mere absence from `resolved` is never treated as failure. With `--include-failed`, failures must come from explicit evidence:
file: `README.md`
> Missingness can bias comparisons; unavailable attempts are not zero-footprint attempts.
