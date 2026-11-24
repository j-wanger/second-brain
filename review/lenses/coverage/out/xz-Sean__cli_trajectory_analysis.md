---
repo: xz-Sean__cli_trajectory_analysis
lens: coverage
---
## Items

### finding: Terminal-Bench difficulty is each task author's label, with no rubric; on 89 tasks, failed/passed trajectories were 150/309 easy, 517/225 medium and 517/76 hard, and a stale table disagreed on 107 of 241 labels
file: `validation/corpus_filtering/metadata_reconciliation.md`
> # E7 metadata reconciliation (89 paper tasks)
file: `validation/corpus_filtering/metadata_reconciliation.md`
> Split by outcome (FAIL = record has `t_err`):
>
> | source | easy F/P | medium F/P | hard F/P |
> |---|---|---|---|
> | pinned_task_yaml | 150/309 | 517/225 | 517/76 |
> | merged_tasks.json | 150/309 | 517/225 | 517/76 |
> | task_stats.md | 322/262 | 558/309 | 304/39 |
>
> How difficulty is determined: it is the `difficulty` field that each task author wrote in `task.yaml` (values easy/medium/hard; no rubric is enforced by the benchmark). The paper's trajectory-level counts simply attach each task's label to every one of its analysed trajectories.
>
> ## Sanity check on `terminal_bench_task_stats.md` (all tasks)
>
> Its per-task table has 241 rows, 241 in common with the pinned checkout; it disagrees with the pinned task.yaml on category for 118 and on difficulty for 107 of them. The header tables of that file (difficulty 64 easy / 120 medium / 57 hard; category counts) equal the pinned checkout's marginals ({'hard': 57, 'easy': 64, 'medium': 120}), but the marginals of its own per-task table are {'hard': 49, 'easy': 71, 'medium': 121}, i.e. the per-task table is inconsistent with the file's own header. The per-task rows therefore do not reflect any version of the benchmark's task.yaml files and must not be used as a metadata source; the pinned task.yaml is authoritative.
limits: Counts are trajectories (failed/passed), not tasks; pooled over the agents in a trajectory corpus on 89 retained tasks; retention itself depended on difficulty (chi2 p=0.017); no rubric or rater identity behind the labels.
decision: evaluation/9 (supports): Author labels track failure here, but they are unrubricked choices and an outdated copy changed many of them. That supports recording which labels, and whose, set the scale.
