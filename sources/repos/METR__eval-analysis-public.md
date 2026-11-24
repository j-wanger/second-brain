---
repo: METR__eval-analysis-public
url: https://github.com/METR/eval-analysis-public
commit: 52cb829c7a2efb2d659285c4b1768d191d97f8d2
studied: 2026-11-16
files_read: [README.md, reports/time-horizon-1-1/params.yaml, reports/time-horizon-1-1/dvc.yaml, reports/time-horizon-1-1/fig_params/figs.yaml, reports/time-horizon-1-1/data/raw/runs.jsonl, src/horizon/compute_task_weights.py, src/horizon/utils/logistic.py, src/horizon/wrangle/bootstrap.py, src/horizon/wrangle/logistic.py]
---
METR's analysis code and run data for the "time horizon" metric of agent capability: the length of task (in human-expert minutes) at which an agent succeeds with a given probability, tracked across model releases.

## Items

### 1. idea: Measure agent capability as a time horizon: fit P(success) against log2 of the time a human expert needs, and report the task length where the fit crosses a success threshold (50% or 80%).
file: `README.md`
> 1. Collecting tasks with known **human completion times**
> 2. Running AI agents on these tasks and recording success/failure
> 3. Fitting a **logistic curve** modeling P(success) as a function of log2(human_minutes)
> 4. Extracting the **"time horizon"** - the task duration where the model hits a success threshold
file: `reports/time-horizon-1-1/fig_params/figs.yaml`
>       success_percents: [50, 80]

### 2. finding: AI agent time horizons have doubled roughly every 7 months.
file: `README.md`
> **Key finding**: AI agent time horizons have been doubling approximately every 7 months.
limits: none stated in the repo (setup and caveats are in the cited paper arXiv 2503.14499); v1.1 runs on an updated task suite and the repo includes a stage comparing its doubling times with v1.0.

### 3. technique: Per-agent run weights correct for repeated runs and task-family size: each run gets 1/(runs in task * sqrt(tasks in family)), normalized to sum to 1, so large families do not dominate the fit.
file: `src/horizon/compute_task_weights.py`
>         - equal_task_weight: each run is 1 / n_run_in_task
>         - invsqrt_task_weight: each run is 1 / (n_run_in_task * sqrt(n_task_in_family))
file: `reports/time-horizon-1-1/fig_params/figs.yaml`
>       weighting: invsqrt_task_weight

### 4. technique: Confidence intervals come from a hierarchical bootstrap that resamples task families, then tasks within them, then runs within them (n_bootstrap 1_000), refitting the logistic each time.
file: `src/horizon/wrangle/bootstrap.py`
>     Perform hierarchical bootstrapping of the data.
>     We don't reweight points-- if we sample a task twice, it should be counted twice.
file: `src/horizon/wrangle/bootstrap.py`
>         "f": "task_family",
>         "t": "task_id",
>         "r": "run_id",
file: `reports/time-horizon-1-1/params.yaml`
> n_bootstrap: 1_000

### 5. technique: Continuous scores enter the binary logistic fit by splitting each fractional run into a weighted 0 and a weighted 1, preserving the total weight and the weighted mean.
file: `src/horizon/utils/logistic.py`
>     # For any fractional y values, split into weighted 0s and 1s
file: `src/horizon/utils/logistic.py`
>         # Weight the 0s by (1-y) and 1s by y
>         w_split = np.concatenate([(1 - y_frac) * w_frac, y_frac * w_frac])

### 6. technique: METR's analysis code tags each task's human time as a measured baseline or an estimate, and converts SWE-bench Verified time buckets to minutes by geometric mean, capping the top bucket at an arbitrary 960 minutes
file: `src/horizon/fetch_swe_bench_runs.py`
> def convert_time_estimate_to_minutes(time_str: str) -> float:
>     def geometric_mean(x: float, y: float) -> float:
>         return (x * y) ** 0.5
>
>     if time_str == "<15 min fix":
>         return geometric_mean(1, 15)
>     elif time_str == "15 min - 1 hour":
>         return geometric_mean(15, 60)
>     elif time_str == "1-4 hours":
>         return geometric_mean(60, 240)
>     elif time_str == ">4 hours":
>         return geometric_mean(240, 960)
>     else:
>         raise ValueError(f"Unknown time format: {time_str}")
file: `src/horizon/fetch_swe_bench_runs.py`
>     2. We use the ensembled annotations for SWE-Bench verified, downloaded from https://openai.com/index/introducing-swe-bench-verified/.
>     3. We use the time estimates from the ensembled annotations to convert the time estimates to minutes, using a geometric mean.
>        Note that the time estimate for the end of the highest time bucket is 960 minutes, which is a somewhat arbitrary choice.
file: `src/horizon/calculate_baseline_statistics.py`
>             num_tasks_with_baselines=len(
>                 {
>                     run["task_id"]
>                     for run in source_runs
>                     if run.get("human_source") == "baseline"
>                 }
>             ),
>             num_tasks_with_estimates=len(
>                 {
>                     run["task_id"]
>                     for run in source_runs
>                     if run.get("human_source") == "estimate"
>                 }
>             ),
decision: evaluation/9 (mechanism): Carries out labelling the reference humans as a choice: each task records whether its time was measured or estimated, and the bucket conversion is documented as arbitrary.
