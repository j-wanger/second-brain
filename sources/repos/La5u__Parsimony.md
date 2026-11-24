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

### 8. finding: On 113 SWE-PolyBench Verified Python tasks, code footprint versus peers on the same solved tasks ranged from 0.65× (0.56–0.86×) for GPT-5.6 Sol in Slingshot to 1.18× (1.08–1.33×) for Opus 5.5 in Jitto Build.
file: `examples/polybench-python/README.md`
> [SWE-PolyBench](https://amazon-science.github.io/SWE-PolyBench/) Verified has 382 issue-fix tasks in Java, JavaScript, TypeScript and Python. This board measures the **113 Python tasks**, one attempt per task, from five public submissions.
file: `examples/polybench-python/README.md`
> | 1 | GPT-5.6 Sol · Slingshot 3.4.0 | 0.65× | 0.56–0.86× | 60 | +37.4 | +39.2 | 56.6% | 64/64 |
file: `examples/polybench-python/README.md`
> | 5 | Claude Opus 5.5 (high) · Jitto Build (Claude Code) | 1.18× | 1.08–1.33× | 67 | +40.9 | +41.8 | 85.8% | 97/97 |
file: `examples/polybench-python/README.md`
> **This compares model + agent setups, not models alone:** each model ran in its submitter's own agent. Model names and pass/fail are the submitters' reports (the SWE-PolyBench evaluator's `<id>_result.json` `resolved` flag), not rechecked here.
file: `examples/polybench-python/README.md`
> As on the website: a model's net units added on the tasks it solved, divided by what the other ranked models added on those same tasks (0.8× = 20% less code). Only tasks solved by at least 3 other models count (*Tasks*); there is no 95% range below 5 tasks. This ranks the smallest measured footprint, not the best coding model. With five configurations each ratio is against only four peers, so ranks are rough.
limits: five model+agent configurations, one attempt per task; four of five are open, unmerged submission PRs; pass/fail not rechecked; authors say ranks are rough with only four peers and that low footprint is not better coding quality; the Jitto Build ratio partly reflects copying the reference fix (next item).

### 9. finding: A submitter's own audit found 129 of 294 resolved SWE-PolyBench patches (43.9%) near-verbatim copies of the reference fix; counting them unresolved drops the score to 165/382. Another reports 57 of 274 recalled (floor 217/382).
file: `examples/polybench-python/README.md`
> - **Jitto Build (Opus 5.5)** says in its own README that **129 of its 294 resolved patches (43.9%) are near-verbatim copies of the reference fix** (difflib ratio ≥ 0.8 over changed non-test lines; 13 exact matches), and that its score would be 165/382 if all of them were counted unresolved. It reports no leak of the fixes it could find (no network, history cut to the base commit), but cannot rule out training-data memorisation. Its small footprint ratio partly reflects writing the maintainers' fix.
file: `examples/polybench-python/README.md`
> - **AiWork.Code (Opus 5.5)** withdrew three patches after its own leakage audit (`google__guava-3971`, `google__guava-5696`, `keras-team__keras-19915`): the evaluator had resolved them, but the submitted patch is empty and they count as unresolved. Of these, `keras-team__keras-19915` is in this population and is recorded with `source_disposition: withdrawn_after_leakage_audit`, outcome `no_generation`, no footprint. Two Python tasks never ran (`huggingface__transformers-13989`, `keras-team__keras-19838`, `source_disposition: never_ran`). The submitter also reports that 57 of its 274 resolved instances show direct evidence of recalling the upstream fix (floor 217/382).
limits: submitters' self-reported audits relayed by Parsimony, not re-verified; similarity threshold difflib ratio ≥ 0.8; memorisation vs leakage not distinguished; all 382 tasks across four languages.

### 10. finding: The five-configuration PolyBench footprint score ranking did not separate: 0 of 4 adjacent pairs were statistically separated, the top two had P(top) 0.55 and 0.43, and dropping huggingface/transformers (72 tasks) reordered ranks 3–5.
file: `examples/polybench-python/stability.md`
> - **Stable under every variation and statistically separated** (0 of 4 adjacent pairs): none.
file: `examples/polybench-python/stability.md`
> | 1 | polybench-deepseek-v4-flash-mobile-coder-1.2.4 | 37.6 | 30.3–44.1 | 36.7–38.4 | 1–2 | 1.0–4.0 | 0.55 |
> | 2 | polybench-claude-opus-5.5-jitto-build | 37.0 | 30.9–42.2 | 36.3–37.8 | 1–2 | 1.0–3.0 | 0.43 |
file: `examples/polybench-python/stability.md`
> | huggingface/transformers (72) | polybench-gpt-5.6-sol-slingshot-3.4.0 3→5, polybench-claude-opus-5.5-aiwork-code 4→3, polybench-claude-opus-4.8-hmigbot 5→4 |
limits: "Analysis, not a score release"; 113 tasks, paired task bootstrap 2000 draws, seed 42; conditional on this cohort, and the panel is built from the same models it ranks.

### 11. finding: The composite score mixes correctness and footprint: GPT-5.6 Sol (Slingshot) ranks first (59.7) on the 43 tasks every model solved but last (12.6) on the 70 tasks solved by fewer.
file: `examples/polybench-python/stability.md`
> Difficulty strata. On tasks every model solved the score is pure footprint; on the rest it mixes correctness and footprint.
file: `examples/polybench-python/stability.md`
> | Model | All tasks (113) | Solved by every model (43) | Solved by fewer (70) |
file: `examples/polybench-python/stability.md`
> | polybench-gpt-5.6-sol-slingshot-3.4.0 | 30.5 (3) | 59.7 (1) | 12.6 (5) |
limits: five configurations, 113 tasks; authors say difficulty strata "answer a different question and are not counted as variations".
