---
repo: METR__eval-analysis-public
lens: coverage
---
## Items

### technique: METR's analysis code tags each task's human time as a measured baseline or an estimate, and converts SWE-bench Verified time buckets to minutes by geometric mean, capping the top bucket at an arbitrary 960 minutes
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
