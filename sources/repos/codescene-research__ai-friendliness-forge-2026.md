---
repo: codescene-research__ai-friendliness-forge-2026
url: https://github.com/codescene-research/ai-friendliness-forge-2026
commit: c7e7afd437cfaecb282b9e7c366ed1dbae06ca2d
studied: 2026-11-16
files_read: [descriptive_stats.ipynb, RQ1_analyze_perplexity.ipynb, RQ2_analyze_breaking.ipynb, RQ3_predictive_power.ipynb, results/claude_tested.jsonl, results/sonnet_tested.jsonl, dataset/python_corp_bleud.jsonl]
---
Analysis notebooks and data for a study of whether code quality (CodeHealth score) makes code easier for LLMs: 5,000 Python competitive-programming files (60 to 120 SLOC) are rewritten by several LLMs and the rewrites are run against tests. There is no README; the task (LLM rewrite in `ref-task`, test `status`) is inferred from the result records.

## Items

### 1. finding: LLM rewrites of healthy code (CodeHealth >= 9) broke tests less often than rewrites of unhealthy code for all 7 models, e.g. gemma 44.26% vs 59.38%, qwen3 19.27% vs 27.85%, claude 3.81% vs 5.19%.
file: `RQ2_analyze_breaking.ipynb`
>        "group     Healthy (≥9)  Unhealthy (<9)\n",
>        "approach                              \n",
>        "claude            3.81            5.19\n",
>        "gemma            44.26           59.38\n",
>        "glm              39.86           50.02\n",
>        "gpt              35.87           47.02\n",
>        "granite          53.54           62.83\n",
>        "qwen3            19.27           27.85\n",
>        "sonnet           13.23           15.97"
file: `RQ2_analyze_breaking.ipynb`
>        "0      0.411       1.308  Chi-square  0.291849  0.439167    19   480    26   \n",
limits: chi-square with Holm correction; differences significant for the five open models (5000 files each) but not for claude and sonnet (1000 files each, p_holm 0.439); single run per file; Python competitive-programming files of 60-120 SLOC; model versions not stated.

### 2. finding: Model perplexity barely differs between healthy and unhealthy code: after one-sided robust-z outlier removal, Mann-Whitney with Holm correction finds tiny, mixed-sign differences for three of five models, all with negligible Cliff's delta.
file: `RQ1_analyze_perplexity.ipynb`
>     "Across five LLMs, Mann–Whitney tests with Holm correction show tiny but statistically detectable ppl differences for three models—with mixed signs—and negligible practical effect overall."
file: `RQ1_analyze_perplexity.ipynb`
>     "After conservative outlier removal, distributional tests show statistically detectable but negligible differences in ppl between Healthy and Unhealthy code, with mixed directions across LLMs and one model showing no difference."
limits: five open models (qwen3, gemma, glm, gpt, granite), 5000 files each before filtering; outliers (robust z > 2.5) removed, which the authors attribute to hardcoded strings and huge integers; one model shows no difference.

### 3. finding: CodeHealth, perplexity and SLOC only weakly predict whether an LLM rewrite passes tests: depth-3 decision trees reach 5-fold CV AUC 0.554 to 0.586, though CodeHealth carries the most importance and a per-SD odds ratio of 1.215 to 1.421.
file: `RQ3_predictive_power.ipynb`
>        "         n_rows  pass_rate  cv_auc_mean  cv_auc_sd  cv_balacc_mean  \\\n",
>        "model                                                                \n",
>        "Qwen       5000      0.764        0.567      0.010           0.553   \n",
>        "gemma      5000      0.482        0.586      0.018           0.565   \n",
>        "glm        5000      0.551        0.554      0.009           0.546   \n",
file: `RQ3_predictive_power.ipynb`
>        "         cv_balacc_sd  OR_codehealth  OR_ppl  OR_sloc          features_used  \n",
>        "model                                                                         \n",
>        "Qwen            0.003          1.347   1.022    1.099  codehealth, ppl, sloc  \n",
>        "gemma           0.019          1.421   0.940    1.007  codehealth, ppl, sloc  \n",
>        "glm             0.014          1.215   0.979    0.957  codehealth, ppl, sloc  \n",
limits: five open models, 5000 files each; decision tree fixed at max_depth=3, min_samples_leaf=25; logistic-regression odds ratios come from a full-data fit on standardized inputs; tokens dropped as collinear with SLOC (Spearman 0.729).
