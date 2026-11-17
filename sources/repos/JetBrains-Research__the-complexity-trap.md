---
repo: JetBrains-Research__the-complexity-trap
url: https://github.com/JetBrains-Research/the-complexity-trap
commit: bf15b5fb7d279679035a007ac9a81084d6b9a89a
studied: 2026-11-16
files_read: [README.md, sweagent/agent/history_processors.py, sweagent/agent/models.py, config/default_no_demo_N=1_M=10.yaml, config/default_no_demo_raw.yaml, config/default_no_demo_checkpoint_same_model_openhands_N=21_M=10.yaml, config/default_no_demo_checkpoint_same_model_openhands_N=21_M=10_masking_M=10.yaml, auxiliary-data/bootstrapped_cis.csv, auxiliary-data/paired_ci_diffs_vs_raw.csv, notebooks/history_traj_investigation.py]
---
A SWE-agent fork accompanying a paper that compares agent context-management strategies (no management, observation masking, LLM summarization, and a hybrid) on SWE-bench Verified for cost and solve rate.

## Items

### 1. idea: For coding agents, simply masking old tool observations matches LLM summarization of history on solve rate while cutting cost about as much; the added complexity of summarization does not pay off by default.
file: `README.md`
> 1. Current efficiency-oriented agent context management methods consistently and significantly reduce cost by around 50% without significantly degrading downstream task performance.
> 2. The more recent LLM-Summary strategy is unable to consistently or significantly outperform a simple Observation Masking baseline, raising concerns about the optimality of the LLM-Summary strategy.

### 2. technique: Observation masking: all but the last n=10 tool observations are replaced by a placeholder giving the omitted line count; the first observation (the task) is never removed; a polling step keeps the prefix stable for prompt caching.
file: `sweagent/agent/history_processors.py`
> _set_content_text(data, f"Old environment output: ({len(text.splitlines())} lines omitted)")
file: `sweagent/agent/history_processors.py`
>         # Note: We never remove the first observation, as it is the instance template
file: `sweagent/agent/history_processors.py`
>     """How many steps to keep between updating the number of observations to keep.
>     This is useful for caching, as we want to remove more and more messages, but every
>     time we change the history, we need to cache everything again.
file: `config/default_no_demo_N=1_M=10.yaml`
>     - type: last_n_observations
>       n: 10

### 3. technique: LLM-Summary: once n=21 unsummarized turns plus the last 10 kept turns accumulate, the oldest 21 turns are summarized into one checkpoint conditioned on the previous checkpoint (or the problem statement); with static checkpointing only the latest summary is kept.
file: `config/default_no_demo_checkpoint_same_model_openhands_N=21_M=10.yaml`
>     - type: summarize_every_n_turns
>       n: 21
>       keep_last_m_turns: 10
>       enable_static_checkpointing: true
file: `sweagent/agent/history_processors.py`
>                 summary_context = f'<PREVIOUS_CHECKPOINT>\n{self._processed_history_cache[-1]["content"]}\n</PREVIOUS_CHECKPOINT>\n' if self._processed_history_cache else \
>                     f'<PROBLEM_STATEMENT>\n{history[1]["content"]}\n</PROBLEM_STATEMENT>\n'
file: `sweagent/agent/history_processors.py`
>     """If enabled we only keep the most recent summary and dynamically update it every n turns to the
>     state we observed in these turns. Otherwise summaries are appended to the history."""

### 4. technique: The summarizer prompt (borrowed from OpenHands) asks for a structured state record with fixed fields: user context, completed, pending, current state, and for code tasks code state, tests, changes, deps and version-control status.
file: `config/default_no_demo_checkpoint_same_model_openhands_N=21_M=10.yaml`
>       You are maintaining a context-aware state summary for an interactive agent. You will be given a list of events corresponding to actions taken by the agent, and the most recent previous summary if one exists. Track:
file: `config/default_no_demo_checkpoint_same_model_openhands_N=21_M=10.yaml`
>       CODE_STATE: (File paths, function signatures, data structures)
>       TESTS: (Failing cases, error messages, outputs)

### 5. technique: When the per-instance API call limit is exhausted, summarization is skipped and a placeholder checkpoint is inserted instead of the raw turns, so the summarizer cannot overrun the budget.
file: `sweagent/agent/history_processors.py`
>                 "content": f"Checkpoint for the last {summarized_turns} turns: (Summary skipped due to API call limit)",

### 6. finding: On SWE-bench Verified (500 instances) with Gemini 2.5 Flash, raw agent solved 0.328; observation masking solved 0.356 at under half the raw mean cost; LLM-Summary solved 0.36 at a mean cost between the two.
file: `auxiliary-data/bootstrapped_cis.csv`
> gemini_2.5_flash-agent-t_0.8-baseline_N_1_M_10.0-verified-500,500,0.356,0.314,0.398,-0.04199999999999998,0.04200000000000004,0.17717132776000002,0.15263841548200002,0.204189485113,-0.024532912278000002,0.027018157352999977
> gemini_2.5_flash-agent-t_0.8-baseline_raw.0-verified-500,500,0.328,0.288,0.37,-0.040000000000000036,0.04199999999999998,0.41483117432,0.34134848920399996,0.495366912488,-0.07348268511600003,0.08053573816800003
> gemini_2.5_flash-agent-t_0.8-turn-summaries-t_0-N_21_M_10_openhands.0-verified-500,500,0.36,0.32,0.4020499999999993,-0.03999999999999998,0.04204999999999931,0.24237275751999998,0.20593491492799998,0.28225601700200004,-0.036437842592,0.039883259482000055
limits: single run per configuration, agent temperature 0.8, bootstrapped confidence intervals overlap (masking 0.314-0.398, summary 0.32-0.40205); cost in the repo's cost units per instance.

### 7. finding: With Qwen3-Coder 480B on SWE-bench Verified, raw agent (499 instances) solved 0.533066132264529; masking solved 0.548 and LLM-Summary 0.538, each at under half the raw mean cost.
file: `auxiliary-data/bootstrapped_cis.csv`
> local-Qwen3-Coder_480B_A35B_Instruct_FP8-baseline_N_1_M_10.0-verified-500,500,0.548,0.504,0.592,-0.04400000000000004,0.04399999999999993,0.60983945528,0.5558769128900001,0.668250988102,-0.05396254238999998,0.058411532821999956
> local-Qwen3-Coder_480B_A35B_Instruct_FP8-baseline_raw.0-verified-500,499,0.533066132264529,0.4909819639278557,0.5771543086172345,-0.04208416833667333,0.044088176352705455,1.2884660433667334,1.0513065464208418,1.5643215309739475,-0.23715949694589167,0.2758554876072141
> local-Qwen3-Coder_480B_A35B_Instruct_FP8-t_0.8-turn-summaries-t_0-N_21_M_10_openhands.0-verified-500,500,0.538,0.496,0.58,-0.04200000000000004,0.041999999999999926,0.6369016283200001,0.582626276616,0.6935688119300001,-0.05427535170400011,0.056667183610000005
limits: locally hosted model, so cost is computed post hoc rather than billed; the raw run covers 499 not 500 instances; single run per configuration.

### 8. finding: Context management is not free for every model: with Gemini 2.5 Flash (Thinking), both LLM-Summary (p 0.0) and observation masking (p 0.0406) significantly lowered solve rate versus raw, while both cut cost.
file: `auxiliary-data/paired_ci_diffs_vs_raw.csv`
> (b) Gemini 2.5 Flash (Thinking),LLM-Summary,gemini_2.5_flash_thinking-agent-t_0.8-turn-summaries-t_0-N_21_M_10_openhands.0-verified-500,gemini_2.5_flash_thinking-agent-t_0.8-baseline_raw.0-verified-500,500,-0.09000000000000002,-0.13,-0.05199999999999999,0.0,-0.30461512548,-0.40737683792299995,-0.20430511782500008,0.0
> (b) Gemini 2.5 Flash (Thinking),Observation Masking,gemini_2.5_flash_thinking-agent-t_0.8-baseline_N_1_M_10.0-verified-500,gemini_2.5_flash_thinking-agent-t_0.8-baseline_raw.0-verified-500,500,-0.040000000000000036,-0.07800000000000001,-0.0020000000000000018,0.0406,-0.3142644884800001,-0.4096234190259999,-0.2244722060749999,0.0
limits: paired bootstrap on 500 common instances, single run each; the README's headline claim of no significant degradation does not hold for this model in the repo's own data.

### 9. finding: Combining LLM-Summary with observation masking cut cost 7% versus masking alone and 11% versus LLM-Summary alone.
file: `README.md`
> 4. Our novel combination of LLM-Summary and Observation Masking results in 7% and 11% cost reductions compared to just Observation Masking and LLM-Summary respectively.
file: `config/default_no_demo_checkpoint_same_model_openhands_N=21_M=10_masking_M=10.yaml`
>     - type: last_n_observations
>       n: 10
limits: none stated in the repo; model, run count and solve-rate effect of the hybrid are not given in the README.
