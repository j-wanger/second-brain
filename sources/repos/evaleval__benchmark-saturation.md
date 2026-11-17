---
repo: evaleval__benchmark-saturation
url: https://github.com/evaleval/benchmark-saturation
commit: 6285e3dda145f575a0ccb3f7f4d70cd429832add
studied: 2026-11-16
files_read: [README.md, analyzer/README.md, analyzer/src/metrics/cursor_notes.md, analyzer/src/metrics/dynamic/saturation_utils.py, analyzer/src/metrics/dynamic/temporal_saturation_metric.py, metrics_output_helm_classic.csv, scripts/analysis_age_saturation.py]
---
Companion code for a paper on AI benchmark saturation: it collects leaderboard snapshots (HELM Classic, HF Open LLM v2), computes a statistical saturation index from the gap between the top and fifth model relative to sampling error, and tracks it over time. The paper's results are not in the repo.

## Items

### 1. idea: A benchmark is saturated when its top models are no longer separable within evaluation uncertainty, so judge saturation by the top-to-fifth score gap relative to its standard error, not by absolute score
file: `analyzer/src/metrics/dynamic/saturation_utils.py`
>     Higher values indicate stronger saturation (top models are clustered
>     within evaluation uncertainty).
file: `analyzer/src/metrics/dynamic/saturation_utils.py`
>         - high: 0.7 ≤ S_index < 0.9 (models largely indistinguishable)
>         - very_high: S_index ≥ 0.9 (no reliable signal for comparison)

### 2. technique: S_index takes top score s1 and fifth score s5, uses n_eff = test_size^0.5, SE per score sqrt(s(1-s)/n_eff), R_norm = (s1-s5)/SE_delta, and S_index = exp(-R_norm^2); the README states a different formula
file: `analyzer/src/metrics/dynamic/saturation_utils.py`
>     s1 = sorted_scores[0]
>     s5 = sorted_scores[4]
>     
>     # Compute metrics
>     n_eff = compute_n_eff(test_set_size, alpha)
>     se_delta = compute_se_delta(s1, s5, n_eff)
>     r_norm = compute_normalized_range(s1, s5, se_delta)
>     s_index = compute_saturation_index(r_norm)
file: `analyzer/src/metrics/dynamic/saturation_utils.py`
>         Standard error SE(s) ≈ sqrt(s(1-s) / n_eff)
file: `analyzer/src/metrics/dynamic/saturation_utils.py`
>     return math.exp(-(r_norm ** 2))
file: `analyzer/README.md`
> S_index = 1 - (R_norm / SE_delta)
file: `analyzer/README.md`
> - `n_eff` = Effective sample size (test_set_size^alpha, default alpha=0.5)

### 3. technique: Saturation over time: models are ordered by submission date, and for each window the S_index is computed over the top 5 of all models submitted so far; time-to-saturation is the first date S_index reaches 0.7
file: `analyzer/src/metrics/dynamic/temporal_saturation_metric.py`
>         top_n: int = 5,
file: `analyzer/src/metrics/dynamic/temporal_saturation_metric.py`
>             # Get ALL models submitted until this time point (from 0 to window_end_idx)
>             models_until_now = valid_models[: window_end_idx + 1]
file: `analyzer/src/metrics/dynamic/temporal_saturation_metric.py`
>             # Check for time-to-saturation (S_index >= 0.7 for the first time)
>             if time_to_saturation is None and metrics["s_index"] >= 0.7:
>                 time_to_saturation = window_models[-1]["submission_date"]
