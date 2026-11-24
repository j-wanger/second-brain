---
repo: ARiSE-Lab__understanding-apr-agents
url: https://github.com/ARiSE-Lab/understanding-apr-agents
commit: 31251be42ca1aa3251890f7b1d1b678462fa1420
studied: 2026-11-16
files_read: [README.md, submission/README.md, submission/results/README.md, submission/results/T1_solve_rates.md, submission/results/T2_unique_counts.md, submission/results/T3_agent_strengths.md, submission/results/T4_clone_detection_similarity.md, submission/results/T6_overfit_rates.md, submission/results/T7_pass_rate_by_tests.md, submission/results/T8_cohens_k.md, submission/results/T9_error_diversity.md, submission/code/reproducer_analysis/README.md, submission/code/reproducer_analysis/analyze_reproducers.py, submission/code/patch_validation_and_tooling/README.md, submission/code/patch_validation_and_tooling/analyze_tooling.py, submission/code/reproduction_test_localization/README.md, submission/code/reproduction_test_localization/reproduction_test_error_diversity/README.md, submission/code/patch_analysis_edit_hunks/README.md]
---
Supplementary materials for an empirical study of automated program repair agents (SWE-agent, OpenHands, Agentless, AutoCodeRover, MASAI) on SWE-bench Verified, holding the LLM backbone fixed (GPT-4o, Claude 3.5 Sonnet) and analysing solve rates, patch similarity, self-verification overfitting, tool use and sampling temperature.

## Items

### 1. finding: Agent self-verification overstates success: SWE-agent Claude 3.5 claimed 51.0% resolved vs 34.6% ground truth, overfit 26.3%; Agentless overfit only 3.6-4.9%
file: `submission/results/T6_overfit_rates.md`
> Overfitting occurs when an agent's patch passes its own reproducer/verification tests but fails the ground truth SWE-bench tests.
file: `submission/results/T6_overfit_rates.md`
> | Agent | Agent Claims Resolved | Ground Truth Resolved | Overfit Rate |
> |-------|----------------------|----------------------|--------------|
> | SWE-agent Claude 3.5 | 248/486 (51.0%) | 168/486 (34.6%) | 128/486 (26.3%) |
> | SWE-agent GPT-4o | 145/447 (32.4%) | 116/447 (26.0%) | 77/447 (17.2%) |
> | Agentless Claude 3.5 | 102/495 (20.6%) | 212/495 (42.8%) | 18/495 (3.6%) |
> | Agentless GPT-4o | 88/491 (17.9%) | 181/491 (36.9%) | 24/491 (4.9%) |
file: `submission/results/T6_overfit_rates.md`
> 4. **Overfit rate increases with difficulty** for most agents
file: `submission/code/reproducer_analysis/README.md`
> | **Overfit rate** | **58.5%** | **55.2%** |
limits: SWE-bench Verified, one run per agent/backbone, n=447-495 trajectories; SWE-agent overfitting is labelled by an LLM reading trajectories ("Uses LLM-based analysis of trajectories"), Agentless by its own test logs, so the two are measured differently; the reproducer_analysis README reports 58.5% / 55.2% "overfit rate" for the same SWE-agent runs under a different denominator, which conflicts with T6's 26.3% / 17.2%.

### 2. finding: Same backbone, different scaffold changes solve rate a lot: GPT-4o Agentless 36.2% vs SWE-agent 23.2%; Claude 3.5 OpenHands 53.0% vs SWE-agent 33.6%; hard tasks stay near zero
file: `submission/results/T1_solve_rates.md`
> | SWE-agent | 71/194 (36.6%) | 44/261 (16.9%) | 1/42 (2.4%) | 0/3 (0.0%) | 116/500 (23.2%) |
> | Agentless | 107/194 (55.2%) | 73/261 (28.0%) | 1/42 (2.4%) | 0/3 (0.0%) | 181/500 (36.2%) |
file: `submission/results/T1_solve_rates.md`
> ## Claude 3.5 Sonnet Backbone
file: `submission/results/T1_solve_rates.md`
> | SWE-agent | 93/194 (47.9%) | 73/261 (28.0%) | 2/42 (4.8%) | 0/3 (0.0%) | 168/500 (33.6%) |
> | OpenHands | 141/194 (72.7%) | 115/261 (44.1%) | 8/42 (19.0%) | 1/3 (33.3%) | 265/500 (53.0%) |
limits: 500 SWE-bench Verified instances, single run per configuration; difficulty tiers are SWE-bench time-to-fix labels (Hard n=42, Very Hard n=3).

### 3. finding: All agents solve far fewer issues with more than one Fail_to_Pass test: Claude 3.5 backbone 50.2% vs 30.6%, GPT-4o 35.7% vs 19.9%; per-agent drops 8.6% to 25.2%
file: `submission/results/T7_pass_rate_by_tests.md`
> | Claude 3.5 | 688/1371 (50.2%) | 188/614 (30.6%) | -19.6% |
> | GPT-4o | 470/1317 (35.7%) | 118/592 (19.9%) | -15.8% |
file: `submission/results/T7_pass_rate_by_tests.md`
> 1. **All agents perform significantly worse on multi-test issues** - drop ranges from 8.6% to 25.2%
limits: SWE-bench Verified (345 issues with <=1 test, 155 with >1); observational stratification, the authors only suggest multi-test issues "likely indicate more complex bugs".

### 4. finding: Interactive agents' correct patches resemble developer patches less: with Claude 3.5, SWE-agent clone rate 33.3% and median Levenshtein 1467 vs Agentless 53.5% and 344
file: `submission/results/T4_clone_detection_similarity.md`
> ### Claude 3.5 Sonnet Backbone
file: `submission/results/T4_clone_detection_similarity.md`
> | **Agentless** | 254 | 68 (26.8%) | 22 (8.7%) | 46 (18.1%) | 118 (46.5%) | 53.5% | 344 | 577 |
> | **AutoCodeRover** | 231 | 60 (26.0%) | 29 (12.6%) | 42 (18.2%) | 100 (43.3%) | 56.7% | 286 | 528 |
> | **OpenHands** | 258 | 37 (14.3%) | 23 (8.9%) | 53 (20.5%) | 145 (56.2%) | 43.8% | 1533 | 58146 |
> | **SWE-agent** | 168 | 11 (6.5%) | 16 (9.5%) | 29 (17.3%) | 112 (66.7%) | 33.3% | 1467 | 2057 |
limits: only resolved patches; clone types assigned by an LLM judge ("using Claude Sonnet 4 as the judge model"); validated on 50 pairs (see item 5).

### 5. finding: LLM clone-type classification agreed with humans at kappa 0.81 (86.0% observed) vs human-human kappa 0.92 on 50 stratified patch pairs; main confusion type-3 vs not-a-clone
file: `submission/results/T8_cohens_k.md`
> - **Sample Size**: 50 patch pairs randomly selected from unique issues
> - **Annotators**: 2 independent human annotators
> - **Categories**: type-1, type-2, type-3, not-a-clone
> - **LLM**: Claude 3.5 Sonnet (used for automated classification)
file: `submission/results/T8_cohens_k.md`
> | Annotator 1 vs Annotator 2 | 94.0% | 26.0% | 0.92 |
> | LLM vs Annotator 1 | 86.0% | 25.6% | 0.81 |
file: `submission/results/T8_cohens_k.md`
> 3. **Main confusion**: between type-3 and not-a-clone (similar structure but different logic)
limits: n=50, two annotators; T8 names Claude 3.5 Sonnet as the classifier while T4 says its labels came from Claude Sonnet 4, so the validated judge may not be the one used.

### 6. finding: Raising sampling temperature from 0.2 to 1.0 for reproduction-test generation raised distinct error types per issue 2.08 to 2.76 (+32.7%) while success fell 47.3% to 43.2%; 40.8% of issues were insensitive
file: `submission/results/T9_error_diversity.md`
> | T=0.2 | 2.08 | — |
> | T=0.6 | 2.44 | +0.36 (+17.3%) |
> | T=1.0 | 2.76 | +0.68 (+32.7%) |
file: `submission/results/T9_error_diversity.md`
> | T=0.2 | 47.3% | — |
> | T=0.6 | 43.4% | -3.9% |
> | T=1.0 | 43.2% | -4.1% |
file: `submission/results/T9_error_diversity.md`
> 3. **40.8% of issues are temperature-insensitive**: Both diversity and success remain stable
limits: 40-sample runs on the Nebius 50 issue subset (49 issues with complete data at T=0.2), Agentless reproduction-test generation with a Sonnet model; error "diversity" counts runtime error types, not distinct fixes.

### 7. technique: To fit long agent trajectories into an LLM judge, shrink observation/action fields (10000/5000 chars, x0.7 per pass, floor 1000), then keep the first and last 40% of steps, and record truncation metadata
file: `submission/code/reproducer_analysis/analyze_reproducers.py`
> MAX_CONTEXT_CHARS = 480000  # ~145k tokens, leaving room for prompt/response (Sonnet max: 200k)
file: `submission/code/reproducer_analysis/analyze_reproducers.py`
>    # Too large - progressively truncate until it fits
>     obs_limit = 10000
>     action_limit = 5000
> 
>     while len(json.dumps(context)) > MAX_CONTEXT_CHARS and obs_limit >= 1000:
file: `submission/code/reproducer_analysis/analyze_reproducers.py`
>         obs_limit = int(obs_limit * 0.7)
>         action_limit = int(action_limit * 0.7)
file: `submission/code/reproducer_analysis/analyze_reproducers.py`
>     # Keep first 40% and last 40% of steps
>     n_steps = len(trajectory)
>     keep_start = int(n_steps * 0.4)
>     keep_end = int(n_steps * 0.4)

### 8. technique: Trajectory-judge rubric counts a fix as verified only if the agent re-ran its reproducer and output showed the bug gone, and orders the judge to keep booleans consistent with its reasoning, JSON only
file: `submission/code/reproducer_analysis/analyze_reproducers.py`
>    - Set to TRUE only if: the agent re-ran the reproducer AND the output confirms the fix worked (bug no longer occurs, correct behavior observed)
>    - Set to FALSE if: the agent didn't re-run the reproducer, OR they re-ran it but the bug still persisted, OR the verification was inconclusive
> 
> CRITICAL: The boolean values MUST be consistent with your reasoning. If your reasoning indicates the fix was incomplete or the issue still persists, then fix_verified_against_reproducer MUST be false.

### 9. finding: On 415 SWE-bench Verified instances with GPT-4o agents, gold diff size rose from 18.8 (Easy) to 102.6 (Hard), while MASAI's patches rose only from 23.1 to 41.2 and Agentless's from 19.6 to 28.9
file: `submission/results/T5_gpt4o_hunk_stats.md`
> # GPT-4o Backbone: Controlled Hunk Analysis
>
> Analysis of patch characteristics across 4 agents using GPT-4o as the backbone LLM.
> Uses **415 common attempted instances** where all agents generated a patch.
>
> ## Ground Truth Reference
> | Category    | # Tasks | Diff Size | Files Edit | Files Add | Repro Files | # Hunks | Hunk Size |
> |-------------|---------|-----------|------------|-----------|-------------|---------|-----------|
> | All         | 415     | 38.0      | 1.25       | 0.00      | 0.00        | 2.40    | 12.93     |
> | Resolved    | 47      | 20.3      | 1.04       | 0.00      | 0.00        | 1.45    | 10.06     |
> | Easy        | 162     | 18.8      | 1.02       | 0.00      | 0.00        | 1.35    | 10.05     |
> | Moderate    | 214     | 37.9      | 1.28       | 0.00      | 0.00        | 2.43    | 14.27     |
> | Hard        | 36      | 102.6     | 2.03       | 0.03      | 0.00        | 5.31    | 17.69     |
> | Very hard   | 3       | 303.7     | 2.00       | 0.00      | 0.00        | 22.33   | 15.97     |
>
> ## Agent Statistics
>
> ### MASAI (GPT-4o)
> | Category    | # Tasks | Diff Size | Files Edit | Files Add | Repro Files | # Hunks | Hunk Size |
> |-------------|---------|-----------|------------|-----------|-------------|---------|-----------|
> | All         | 415     | 29.1      | 1.05       | 0.00      | 0.00        | 1.89    | 13.57     |
> | Resolved    | 148     | 23.7      | 1.03       | 0.00      | 0.00        | 1.66    | 12.31     |
> | Easy        | 162     | 23.1      | 1.03       | 0.00      | 0.00        | 1.56    | 12.24     |
> | Moderate    | 214     | 31.3      | 1.06       | 0.00      | 0.00        | 2.01    | 14.19     |
> | Hard        | 36      | 41.2      | 1.08       | 0.00      | 0.00        | 2.42    | 15.84     |
> | Very hard   | 3       | 57.3      | 1.00       | 0.00      | 0.00        | 4.33    | 13.33     |
>
> ### Agentless (GPT-4o-1120)
> | Category    | # Tasks | Diff Size | Files Edit | Files Add | Repro Files | # Hunks | Hunk Size |
> |-------------|---------|-----------|------------|-----------|-------------|---------|-----------|
> | All         | 415     | 22.6      | 1.09       | 0.00      | 0.00        | 1.37    | 11.82     |
> | Resolved    | 163     | 19.2      | 1.02       | 0.00      | 0.00        | 1.21    | 10.99     |
> | Easy        | 162     | 19.6      | 1.02       | 0.00      | 0.00        | 1.27    | 10.50     |
> | Moderate    | 214     | 23.5      | 1.12       | 0.00      | 0.00        | 1.38    | 12.36     |
> | Hard        | 36      | 28.9      | 1.28       | 0.00      | 0.00        | 1.61    | 14.06     |
> | Very hard   | 3       | 42.3      | 1.00       | 0.00      | 0.00        | 2.67    | 17.17     |
limits: Descriptive table, no test; GPT-4o backbone only; Easy/Moderate/Hard are SWE-bench Verified annotator time buckets (the repo does not define them here); Very hard has 3 tasks; agent patch sizes include unresolved attempts.
decision: evaluation/9 (against): On human-time-hard tasks the needed edit grows several-fold while agents' edits stay small, so edit size does carry difficulty signal, which cuts against dismissing size.
