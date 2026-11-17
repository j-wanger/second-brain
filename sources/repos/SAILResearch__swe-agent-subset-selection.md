---
repo: SAILResearch__swe-agent-subset-selection
url: https://github.com/SAILResearch/swe-agent-subset-selection
commit: 74bb414fbe7662a7cfdfd2e78b22fdecc53d0389
studied: 2026-11-16
files_read: [README.md, pipeline/README.md, rq1_baselines/outputs/reproduced_values.md, rq2_trajectory_aware/outputs/reproduced_values.md, rq2_trajectory_aware/outputs/tables/table5_embedding_rmse.csv, rq2_trajectory_aware/outputs/tables/table6_paper_vs_reproduced.csv, rq2_trajectory_aware/outputs/tables/single_setup_embedding.md, rq3_ablation/outputs/reproduced_values.md, rq4_cost/outputs/reproduced_values.md, rq4_cost/outputs/tables/table8_cost_profile.csv, rq4_cost/outputs/tables/table9_cost_savings.csv, supporting/outputs/reproduced_values.md, supporting/outputs/single_setup_consistency/consistency_summary.md, pipeline/cost_per_trajectory.py, pipeline/sanitize.py, pipeline/sanitize_leakage.py, pipeline/sanitize_validate.py, pipeline/sanitization_rules/multi_model.py, pipeline/selection/groups.py, pipeline/selection/algorithms.py, pipeline/selection/metrics.py, pipeline/selection/splits.py]
---
Replication package for a paper on choosing a small subset of a coding-agent benchmark (SWE-Bench Verified, SWE-rebench) for cheap regression testing: instances are grouped by historical pass/fail outcomes and picked within groups from sanitized trajectory embeddings, and the subset is judged by how closely its resolve rate tracks the full benchmark's on later runs.

## Items

### 1. idea: For cheap agent regression testing, pick a benchmark subset stratified by each instance's past pass/fail record; outcome grouping, not repository or content clustering, carries most of the accuracy.
file: `README.md`
> The paper proposes selecting a small subset of benchmark instances for regression-testing software engineering agents:
> instances are grouped by their historical pass/fail outcomes, and within each group the subset is chosen
> deterministically from sanitized trajectory embeddings.
file: `rq3_ablation/outputs/reproduced_values.md`
> | Summary box / Finding titles | Removing outcome grouping raises RMSE by (%) | 30-37 | 30.50-36.70 | Table 7 values |

### 2. finding: Stratifying by exact pass count (Consist-Strat) cuts median RMSE vs random subsets by 51% (single-setup), 31-32% (multi-model), 40-42% (multi-agent); at a 5% subset multi-model RMSE falls from 0.11 to 0.07.
file: `rq1_baselines/outputs/reproduced_values.md`
> | Finding 1.1 | Median RMSE reduction vs Random, Single-setup (% over the four subset sizes) | 51 | 50.54-51.15 | 100*(median_Random - median_ConsistStrat)/median_Random |
> | Finding 1.1 | Median RMSE reduction vs Random, Multi-model (% over the four subset sizes) | 31-32 | 31.57-31.91 | 100*(median_Random - median_ConsistStrat)/median_Random |
> | Finding 1.1 | Median RMSE reduction vs Random, Multi-agent (% over the four subset sizes) | 40-42 | 39.57-42.33 | 100*(median_Random - median_ConsistStrat)/median_Random |
> | Finding 1.1 | 5% subset, Random median RMSE, Single-setup | 0.07 | 0.0744 | rmse.median |
> | Finding 1.1 | 5% subset, Consist-Strat median RMSE, Single-setup | 0.04 | 0.0367 | rmse.median |
> | Finding 1.1 | 5% subset, Random median RMSE, Multi-model | 0.11 | 0.1090 | rmse.median |
> | Finding 1.1 | 5% subset, Consist-Strat median RMSE, Multi-model | 0.07 | 0.0746 | rmse.median |
file: `README.md`
> | `multi_model` | Multi-model | 6 OpenHands runs with different models on SWE-Bench Verified (500 instances, 3,000 trajectories) |
limits: evaluated over 1,000 synthetic distributions of 250 instances each for multi-model and multi-agent; single-setup is evaluated over 9 window sizes, and its significance is Holm p=0.0273 with W/T/L=8/0/0 rather than the paper's printed p<0.001, 1000/0/0 (the reproduction file's own note); the random baseline uses 500 seeds.

### 3. finding: Stratifying by repository gives negligible benefit over random (<2% on multi-model and multi-agent) and is erratic on single-setup (-17.3% to +7.9%); crossing repository with pass count makes multi-model 5% RMSE 11% worse.
file: `rq1_baselines/outputs/reproduced_values.md`
> | Summary box | Repository Stratification provides negligible benefits (<2%) | <2% | multi-model/multi-agent gains 0.45% to 2.00%; single-setup: -2.2%, 7.9%, 7.9%, -17.3% | median reduction vs Random, all subset sizes |
file: `rq1_baselines/outputs/reproduced_values.md`
> | Finding 1.2 | Multi-model 5%: degradation of Repo x Consist vs Consist-Strat (%) | 11 | 11.3945 | 100*(RepoConsist - Consist)/Consist, medians |
limits: none stated beyond the dataset setup (SWE-Bench Verified runs and SWE-rebench reruns of OpenHands with Qwen3-Coder).

### 4. technique: Outcome strata are one group per exact number of training runs an instance passed; slots are allotted proportionally (largest remainder), and within each group the k instances nearest the group's mean embedding are taken.
file: `pipeline/selection/groups.py`
> def consistency_groups(population, train_runs):
>     """One group per exact number of passed training runs."""
>     counts = pass_counts(population, train_runs)
>     return {c: np.flatnonzero(counts == c) for c in range(len(train_runs) + 1) if np.any(counts == c)}
file: `pipeline/selection/groups.py`
> def proportional_quotas(groups, subset_size):
>     """Slots per group, proportional to group size (largest-remainder method), keys in string order."""
file: `pipeline/selection/algorithms.py`
> def centroid(embeddings, candidates, k):
>     """Centroid: the k candidates closest to the mean embedding of the candidates."""
file: `pipeline/selection/algorithms.py`
> def geometric_within_groups(algorithm, groups, quotas, embeddings, has_embedding, distances, similarities, n_instances):
>     """Embedding-Within-Strata: apply a geometric algorithm inside every group, up to the group's quota.

### 5. technique: Subsets are scored with temporal splits: every combination of W earlier runs is training data, all later runs are test runs, and error is the signed gap between subset and full-population resolve rate per test run (RMSE and MaxErr).
file: `pipeline/selection/splits.py`
> def temporal_splits(n_runs, window):
>     """All (training runs, test runs) with ``window`` training runs and at least one later test run.
>
>     Every combination of ``window`` runs is a training set; the test runs are all runs after its latest run.
file: `pipeline/selection/metrics.py`
> def run_errors(test_outcomes, selected, population_rates):
>     """Signed difference between the subset's and the population's resolve rate, per test run."""
>     return np.mean(test_outcomes[selected], axis=0) - population_rates

### 6. finding: Picking centroid-nearest trajectories within outcome strata beats the best stratified-random baseline by 3-11% mean RMSE at 5% and 10% subsets, and cuts worst-case error 38-46% vs the baseline's 95th-percentile draw; gains narrow at 20-30%.
file: `rq2_trajectory_aware/outputs/reproduced_values.md`
> | Abstract / RQ2 headline | Centroid Pooled reduces mean RMSE at 5% and 10% by (%) | 3-11 | 3.09-11.40 | stored imp_rmse, both datasets |
file: `rq2_trajectory_aware/outputs/reproduced_values.md`
> | Abstract / RQ2 headline | MaxErr reduction vs the 95th-percentile draw at 5% and 10% (%) | 38-46 | 37.95-46.04 | extract: same with the P95 seed |
file: `rq2_trajectory_aware/outputs/reproduced_values.md`
> | Sensitivity: sizes and datasets | Improvement is greatest at 5% and 10% and narrows at 20% and 30% | narrows | 5%: +7.0%, 10%: +7.2%, 20%: +0.6%, 30%: +1.9% (Centroid Pooled, mean of both datasets) | stored imp_rmse |
file: `rq2_trajectory_aware/outputs/reproduced_values.md`
> | Table 6 | Core/Edge Pooled, Medoid Pooled, FL Pooled and KS Pooled rows | 128 cells | 7 of 128 cells equal the printed value; largest absolute difference in MaxErr 0.58 percentage points (Multi-Model, 5%, FL Pooled: printed 13.57, reproduced 14.15); every cell is listed in rq2_trajectory_aware/outputs/tables/table6_paper_vs_reproduced.csv; see the README section 'Differences from the printed tables' | generated table compared with common/paper_values.py |
file: `rq2_trajectory_aware/outputs/tables/single_setup_embedding.md`
> | 5% | Centroid Pooled | 0.0437 | +24.9 | 0.008 | 0.078 | −1.000 (L) | 0/0/8 | 5.34 | +22.4 | −2.3 | −23.7 |
limits: multi-model and multi-agent only (1,000 synthetic distributions); in the single-setup 10-run group (one model, reruns) Centroid Pooled is 24.9% worse than Consist-Strat at 5% (n=8 window sizes, Holm p=0.078); in multi-agent at 20-30% it is on par; only 7 of 128 non-centroid Table 6 cells reproduce the printed value.

### 7. finding: Removing outcome grouping (pure embedding) raises RMSE 30-37%, replacing it with clustering 9-16%, and shortlist-then-random 21-26%, against the outcome-stratified centroid method.
file: `rq3_ablation/outputs/reproduced_values.md`
> | Summary box / Finding titles | Removing outcome grouping raises RMSE by (%) | 30-37 | 30.50-36.70 | Table 7 values |
> | Summary box / Finding titles | Replacing outcome grouping with clustering raises RMSE by (%) | 9-16 | 9.04-15.73 | Table 7 values |
> | Summary box / Finding titles | Shortlist then Random sampling raises RMSE by (%) | 21-26 | 20.83-25.53 | Table 7 values |
file: `rq3_ablation/outputs/reproduced_values.md`
> | Fig. 7 / Approach | Total configurations, Multi-model (control method excluded) | 76 | 76.0000 | sum of the six families |
limits: best configuration of each family on multi-model and multi-agent, 1,000 synthetic distributions; all Holm p<0.001 with large Cliff's delta per the reproduction file.

### 8. finding: Pooled trajectory embeddings (first/middle/last step, mean, std) beat time-series embeddings in 31 of 40 cells by mean RMSE, but only 17 of 40 by median RMSE.
file: `rq2_trajectory_aware/outputs/reproduced_values.md`
> | Section 7.2 (implications) | Pooled embeddings match or outperform time-series embeddings in most configurations, by mean RMSE | most | pooled lower in 31, tie in 0, time-series lower in 9 of 40 cells | rq2_trajectory_aware/outputs/pooled_vs_time_series.csv |
> | Section 7.2 (implications) | Pooled embeddings match or outperform time-series embeddings in most configurations, by median RMSE | most | pooled lower in 17, tie in 0, time-series lower in 23 of 40 cells | rq2_trajectory_aware/outputs/pooled_vs_time_series.csv |
file: `pipeline/README.md`
> `embed.py` embeds every step with Nomic Embed v1.5 (pinned revision, 768 dimensions) and writes a time-series
> matrix (steps x 768) and a pooled vector (first, middle and last step, mean, standard deviation: 3,840 values) per
> trajectory, both float32.
limits: the paper's claim "match or outperform in most" holds by mean but not by median (the reproduction file's own numbers); Nomic Embed v1.5 only.

### 9. technique: Before embedding agent trajectories, mask outcome-leaking tokens found by G2 keyness between passing and failing runs, then check with a TF-IDF + logistic-regression probe that pass/fail is no longer predictable from the text.
file: `pipeline/sanitize_leakage.py`
> Splits the parsed corpus into passing and failing trajectories, counts every token in both groups and
> computes the log-likelihood ratio G2. Tokens with G2 above the chi-square critical value for p < 0.001 are
> flagged for review.
file: `pipeline/sanitize_validate.py`
> 1. Outcome probe. A TF-IDF + logistic-regression (SGD) classifier predicts pass/fail from the text of at
>    most 5,000 trajectories, once on the parsed corpus and once on the sanitized corpus (70/30 split), plus
>    an ablation on the sanitized corpus with a list of task-related terms removed.
file: `pipeline/sanitize.py`
> 2. deletes test-runner progress bars (datasets that define a pattern for them) and the outcome-leakage terms,
> 3. replaces identifier shapes by typed placeholders,

### 10. technique: Agent token cost is estimated "triangularly": each assistant turn pays the whole prior conversation as input plus its own message, with tool outputs capped at 10,000 tokens and tokens counted as characters / 4.
file: `pipeline/cost_per_trajectory.py`
> Tokens are counted as characters / 4. Two costs are recorded per trajectory: the flat sum of all message tokens,
> and the triangular cost, in which every assistant turn pays for the whole conversation before it as input and for
> its own message as output. Tool outputs enter the conversation capped at 10,000 tokens, as agent frameworks
> truncate long observations.
file: `pipeline/cost_per_trajectory.py`
> CHARS_PER_TOKEN = 4.0
> MAX_OBSERVATION_TOKENS = 10000

### 11. finding: Across 3000 OpenHands trajectories, 99.3% of tokens are input; per-instance cost varies up to 492x; Sonnet 4 takes 69.7 steps and 1.89M tokens per instance vs GPT-5's 31.2 steps and 0.70M; a k% subset costs about k% of a full run.
file: `rq4_cost/outputs/reproduced_values.md`
> | Section 6.4 text | Input share of the token volume (%) | 99.3 | 99.3000 | aggregate.input_share_pct |
> | Section 6.4 text | Sonnet 4 steps per instance | 69.7 | 69.7000 | mean_steps |
> | Section 6.4 text | GPT-5 steps per instance | 31.2 | 31.2000 | mean_steps |
file: `rq4_cost/outputs/reproduced_values.md`
> | Section 6.4 text | Sonnet 4 mean cost per instance (M) | 1.89 | 1.8889 | per_instance.mean |
> | Section 6.4 text | GPT-5 mean cost per instance (M) | 0.70 | 0.7012 | per_instance.mean |
file: `rq4_cost/outputs/reproduced_values.md`
> | Finding 4.1 | Per-instance cost differs by up to (x) | 492 | 492.7000 | aggregate.per_trajectory.cost_ratio_max_to_min |
> | Finding 4.1 | A k% subset consumes k% of the token cost on average (to one decimal place) | k% | 5%: 5.0, 10%: 10.02, 20%: 20.01, 30%: 29.99 | savings_empirical.aggregate.*.weighted_mean_cost_share_pct |
file: `rq4_cost/outputs/reproduced_values.md`
> | Section 6.4 text | Trajectories measured | 3000 | 3000.0000 | aggregate.num_trajectories |
limits: multi-model dataset only (six OpenHands runs on SWE-Bench Verified); tokens estimated as characters / 4 with tool outputs capped at 10,000 tokens, not provider-billed counts.
