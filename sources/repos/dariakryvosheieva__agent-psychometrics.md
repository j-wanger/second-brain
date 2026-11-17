---
repo: dariakryvosheieva__agent-psychometrics
url: https://github.com/dariakryvosheieva/agent-psychometrics
commit: 1c34d34a0ee82c92b1c63deb834495c5440bd362
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, experiment_new_tasks/README.md, experiment_new_agents/README.md, experiment_new_benchmarks/README.md, experiment_new_responses/README.md, experiment_adaptive_testing/README.md, llm_judge_feature_extraction/README.md, llm_judge_feature_extraction/AGENT_NOTES.md, llm_judge_feature_extraction/batched_extractor.py, llm_judge_feature_extraction/api_client.py, llm_judge_feature_extraction/auditor_agent/inspect_tasks.py, llm_judge_feature_extraction/auditor_agent/run_auditor.py, swebench_irt/model_scaffold_combine.py, swebench_irt/train_model_scaffold_shared.py]
---
Research code for predicting per-task success of coding agents on agentic benchmarks (SWE-bench Verified/Pro, GSO, Terminal-Bench 2.0) with Item Response Theory, using embedding and LLM-judge task features to predict difficulty and splitting agent ability into LLM and scaffold components.

## Items

### 1. finding: Predicting difficulty of unseen tasks from task features lifts success-prediction AUC from a 0.6569-0.7335 baseline to 0.7591-0.8419 (combined embedding + LLM-judge), against an oracle of 0.9139-0.9447.
file: `experiment_new_tasks/README.md`
> | Benchmark | Baseline | Embedding | LLM-as-a-Judge | Combined | Oracle |
> |-----------|----------|-----------|----------------|----------|--------|
> | SWE-bench Verified | 0.7175 | 0.8237 | 0.8409 | **0.8419** | 0.9447 |
> | SWE-bench Pro | 0.6569 | 0.7529 | 0.7417 | **0.7591** | 0.9183 |
> | GSO | 0.7137 | 0.7610 | 0.7856 | **0.8044** | 0.9139 |
> | Terminal-Bench 2.0 | 0.7335 | 0.7744 | 0.8059 | **0.8101** | 0.9317 |
file: `experiment_new_tasks/README.md`
> The main New Tasks run repeats the task-level 5-fold cross-validation over
> `N=20` different shuffled fold seeds.
limits: 5-fold task-level CV over 20 fold seeds, seed-level bootstrap with Holm-Bonferroni correction; 1PL IRT; agents per benchmark range from 14 (SWE-bench Pro) to 134 (Verified); judge features from Claude Opus 4.6.

### 2. finding: Most of the LLM-judge signal comes from the problem statement alone (Verified 0.7175 baseline to 0.7869); adding tests and gold solution reaches 0.8481, and dropping the test patch costs only 1-3 AUC points.
file: `experiment_new_tasks/README.md`
> | Baseline | 0.7175 | 0.6569 | 0.7137 | 0.7335 |
> | Problem | 0.7869 | 0.7184 | 0.7277 | 0.7986 |
> | + Auditor | 0.7981 | 0.7373 | 0.7284 | 0.8073 |
> | + Test | 0.8338 | 0.7459 | 0.7287 | 0.8073 |
> | + Solution (Full) | 0.8481 | 0.7507 | 0.7952 | 0.8099 |
file: `experiment_new_tasks/README.md`
> contributes information beyond what the solution already provides. AUC drops
> by 1-3 points versus + Solution (Full), so test-patch features are not
> redundant given the solution but are not load-bearing either.
limits: Claude Opus 4.6 judge; four benchmarks; auditor features fixed (from GPT 5.4) and not re-extracted per level.

### 3. finding: The judge model used to rate task features matters unevenly: on GSO, Claude Opus 4.6 features give AUC 0.8044 vs 0.7008 for GPT-5.4, while on the other three benchmarks the backbones are close.
file: `experiment_new_tasks/README.md`
> | Benchmark | Claude Opus 4.6 | GPT-5.4 | Claude Sonnet 4.6 |
> |-----------|----------------|---------|-------------------|
> | SWE-bench Verified | **0.8419** | 0.8350 | 0.8383 |
> | SWE-bench Pro | 0.7591 | **0.7597** | 0.7579 |
> | GSO | **0.8044** | 0.7008 | 0.7464 |
> | Terminal-Bench 2.0 | 0.8101 | 0.8284 | **0.8303** |
limits: 12 non-repository-state features re-extracted per backbone; 3 repository-state features held constant; GSO has 102 tasks and 15 agents.

### 4. finding: Adaptive task selection with an LLM+scaffold ability prior estimates a new agent's ability to MAE about 0.5 in about 5 tasks, versus about 15 (Fisher, weak prior) and 20 (random); methods converge by about 40 tasks.
file: `experiment_adaptive_testing/README.md`
> ## Headline numbers (SWE-bench Verified, split_seed=2, 30 held-out pairs)
> 
> - Prior alone (`K = 0`): MAE 0.79; matched by Random only after ~10 tasks.
> - To reach MAE ≈ 0.5: Fisher + IRT-Agent needs ≈ 5 tasks; Fisher + weak ≈ 15; Random ≈ 20.
> - Methods converge by `K ≈ 40`; the prior is washed out by the data.
file: `experiment_adaptive_testing/README.md`
> `--split_seed 2` is the canonical seed: it passes the eligible-pairs filter in `stable_k_fold_split_agent_pairs` (LLMs and scaffolds with only one observation are dropped, so the held-out pair's marginals are guaranteed in training). Several other seeds fail this check; if you change the seed, expect a `RuntimeError` on bad ones.
limits: SWE-bench Verified only; one split seed (2), several other seeds fail the eligibility filter; 30 held-out (LLM, scaffold) pairs; ground truth is the MAP estimate from all 500 responses; bootstrap CIs on the mean across agents.

### 5. technique: Agent ability is modeled as the sum of a per-LLM and a per-scaffold IRT ability, so an unseen LLM-scaffold pair can be scored if each component was seen elsewhere.
file: `swebench_irt/model_scaffold_combine.py`
>     """Combine model and scaffold theta values into an agent-level ability."""
>     model = float(theta_model)
>     scaffold = float(theta_scaffold)
>     combine_norm = normalize_theta_combine(combine)
>     sign = 1.0 if (model + scaffold) >= 0.0 else -1.0
> 
>     if combine_norm == "sum":
>         return model + scaffold
file: `experiment_new_agents/README.md`
> - The held-out `(LLM, scaffold)` pair is not jointly observed in training.
> - The held-out LLM is observed in at least one training pair.
> - The held-out scaffold is observed in at least one training pair.

### 6. technique: LLM-judge feature extraction groups features by the information level they may see, builds one cacheable prefix per level, and sends at most 7 features per call, running a level's batches sequentially to hit the prompt cache.
file: `llm_judge_feature_extraction/batched_extractor.py`
> Groups features by InfoLevel, builds a shared cacheable prefix per level,
> then splits into batches of <=7 features per API call. Merges all batch
> results into a single dict per task.
file: `llm_judge_feature_extraction/batched_extractor.py`
>         Batches within a level run sequentially for prefix cache hits.
file: `llm_judge_feature_extraction/api_client.py`
>                     "cache_control": {"type": "ephemeral"},

### 7. technique: Repository-state features are rated by an auditor agent with bash and python tools (240 s timeout, 100-message limit) inside the task's Docker image, which holds only the repo at the base commit, not tests or gold patches.
file: `llm_judge_feature_extraction/auditor_agent/inspect_tasks.py`
>     auditor_agent = basic_agent(
>         init=system_message(build_auditor_system_prompt(task_type=task_type)),
>         tools=[bash(timeout=240), python(timeout=240)],
>         max_attempts=max_attempts,
>         message_limit=message_limit,
>         submit_description="Submit your JSON audit report with all 8 features rated.",
>     )
file: `llm_judge_feature_extraction/auditor_agent/inspect_tasks.py`
>     message_limit: int = 100,
file: `llm_judge_feature_extraction/AGENT_NOTES.md`
> The Docker container (`/testbed`) contains only the repo source code at the base commit —
> no benchmark scripts, test patches, or gold patches are present.

### 8. idea: When evaluating a predictor of agent success on held-out tasks, refit the IRT model on training tasks only; difficulties from a model fit on all tasks leak the test outcomes and serve only as an oracle bound.
file: `experiment_new_tasks/README.md`
> The IRT model is trained separately on train tasks to avoid data leakage. A full IRT model trained on all tasks is used only for the Oracle upper bound.
