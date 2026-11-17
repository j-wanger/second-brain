---
repo: ebtesam25__diffmodel-esem
url: https://github.com/ebtesam25/diffmodel-esem
commit: 28fcb3389dab7e539ecb2cc318e4cd2edb124eb5
studied: 2026-11-16
files_read: [README.md, rq1/README.md, rq2/README.md, rq3/README.md, data/README.md, data/dataset_summary.json, lib/replication/split.py, lib/replication/tuned_evaluation.py, results/paper_run/tables/family_ablation_metrics.csv, results/paper_run/task_level_run/any_success_xgb/any_success_all_models_test_metrics.json, results/paper_run/task_level_run/any_success_xgb/any_success_xgb_shap_feature_importance.csv, results/paper_run/task_level_run/pass_rate_xgb/pass_rate_all_models_test_metrics.json, results/paper_run/task_level_run/pass_rate_xgb/pass_rate_xgb_shap_feature_importance.csv]
---
Replication package for an empirical paper ("What makes software issue resolution tasks difficult?") that predicts a coding agent's success on SWE-style tasks from static features of the gold patch, the repository and the prompt, using gradient-boosted trees and SHAP.

## Items

### 1. finding: Static task features predict whether an agent solves a task: XGBoost test ROC-AUC 0.8631226623172059 for any_success, R2 0.40833839501395086 for pass rate
file: `results/paper_run/task_level_run/any_success_xgb/any_success_all_models_test_metrics.json`
>     "XGBoost": {
>       "auc": 0.8631226623172059,
file: `results/paper_run/task_level_run/pass_rate_xgb/pass_rate_all_models_test_metrics.json`
>     "XGBoost": {
>       "rmse": 0.350352185380572,
>       "mae": 0.27634240156044876,
>       "r2": 0.40833839501395086
file: `data/README.md`
> Generated from Qwen3-Coder-480B trajectories in CoderForge-Preview (OpenHands v0.52.1, up to 8 runs per task):
file: `data/README.md`
> 80/20 holdout, stratified on `any_success`, `random_state=42` (36,615 train / 9,154 test):
limits: one agent model (Qwen3-Coder-480B) and one scaffold (OpenHands v0.52.1), up to 8 runs per task; 45,769 tasks from SWE-Smith and SWE-Rebench only (R2E-Gym excluded); one random seed (42). The split is task-level, not grouped by repository (`lib/replication/split.py`), across 1,553 repos, so repo-level leakage is not ruled out (my observation, not stated by the authors). Gold-patch features are not available for unseen real tasks, so this measures task difficulty, not a deployable pre-run predictor.

### 2. finding: Prompt features alone barely predict success (AUC 0.5989815850642412; pass-rate R2 0.02451862599014709); patch features alone reach AUC 0.8462644231438646, repo 0.838616507325682, all 54 features 0.8629894339783555
file: `results/paper_run/tables/family_ablation_metrics.csv`
> pass_rate,prompt,27,False,0.4498602578491889,0.41711247294672404,0.02451862599014709,,,,
file: `results/paper_run/tables/family_ablation_metrics.csv`
> any_success,patch,13,False,,,,0.8462644231438646,0.8462644231438646,0.9054877611594404,0.13541841506958008
> any_success,repo,14,False,,,,0.838616507325682,0.838616507325682,0.9013926807001575,0.1373574286699295
> any_success,prompt,27,False,,,,0.5989815850642412,0.5989815850642412,0.7372046721209156,0.21406719088554382
file: `results/paper_run/tables/family_ablation_metrics.csv`
> any_success,patch+repo+prompt,54,False,,,,0.8629894339783555,0.8629894339783555,0.9161731898432707,0.12879449129104614
limits: same dataset, agent and split as item 1; prompt features are 27 static text statistics, not semantic content, so "prompt does not matter" does not follow.

### 3. finding: Top SHAP drivers of success are edit shape: lines deleted (0.4063009888619255), hunk count (0.26101255915239235), mean hunk gap (0.19570938084748277), ahead of repository-size features
file: `results/paper_run/task_level_run/any_success_xgb/any_success_xgb_shap_feature_importance.csv`
> patch_lines_deleted,0.4063009888619255
> patch_num_hunks,0.26101255915239235
> patch_hunk_gap_mean,0.19570938084748277
> repo_top_level_dir_count,0.15324864045224795
limits: SHAP on one tuned XGBoost model for one agent; associations, not causal effects; 9 collinear features were removed by VIF (threshold 10) before fitting.

### 4. idea: Benchmark task difficulty for agents is largely a property of how scattered the fix is across the codebase, so evaluation sets should report and stratify by edit fragmentation and repo size, not only by issue description
file: `rq3/README.md`
> | `run_stratified_shap_analysis.py`       | **RQ3 §4.3.2** | Easy / mid-band / hard SHAP composition, prompt top-5 rates, and R(x) |
file: `results/paper_run/task_level_run/any_success_xgb/any_success_xgb_shap_feature_importance.csv`
> patch_num_hunks,0.26101255915239235
> patch_hunk_gap_mean,0.19570938084748277
