---
repo: microsoft__acon
url: https://github.com/microsoft/acon
commit: d63f9ae18959dc7215ff62899c94c5e8c56847ae
studied: 2026-11-16
files_read: [README.md, experiments/appworld/README.md, src/productive_agents/ctxopt/base.py, src/productive_agents/ctxopt/history_optimizer.py, src/productive_agents/ctxopt/obs_optimizer.py, src/productive_agents/agents/memory.py, experiments/appworld/configs/context_opt/gpt-4.1_history.yaml, experiments/appworld/configs/context_opt/gpt-4.1_obs.yaml, experiments/smolagents/configs/context_opt/discard_history_keep5.yaml, experiments/appworld/prompts/context_opt/prompt_history_v2.jinja, experiments/appworld/prompts/context_opt/prompt_user.jinja, experiments/prompt_optimizer/prompts/history_regression_prompt.jinja, experiments/prompt_optimizer/prompts/history_context_reducer_analysis_prompt.jinja, experiments/prompt_optimizer/unified_update_history_prompt.py, experiments/prompt_optimizer/unified_compress_update_history_prompt.py]
---
Research code for ACON (arXiv 2510.00615): LLM-based compression of long-horizon agent history and tool observations, with a loop that optimizes the compression guideline from failures caused by compression, then distills the compressor (and the agent) into LoRA adapters on a smaller local model. Benchmarks: AppWorld, OfficeBench, multi-objective QA. The repo holds no result numbers; those are in the paper.

## Items

### 1. technique: History compression triggers when the to-be-summarized history exceeds 4096 tokens; the session is rebuilt as system prompt + original task + `<HISTORY_SUMMARY>` + last k raw turns (k=1), and the summary replaces rather than accumulates.
file: `experiments/appworld/configs/context_opt/gpt-4.1_history.yaml`
> history_summarization_threshold: 4096
> preserve_last_k_turns: 1
> history_summary_rule: "reset"
file: `src/productive_agents/agents/memory.py`
> if self.history_summary_rule == "reset":
>                     # Reset the previous history summary after optimization
>                     user_prompt = self.first_user_prompt + \
>                         "\n\n<HISTORY_SUMMARY>\n" + \
>                         optimized_history + \
>                         "\n</HISTORY_SUMMARY>"
file: `src/productive_agents/agents/memory.py`
> # 1. start a new session
>             # 2. add a system prompt on the top
>             # 3. then add the optimized history as user message
>             # 4. add the preserved last k turns

### 2. technique: Observation compression is gated per tool result: only observations over 256 tokens go to an LLM that writes reasoning, then a "minimal but sufficient" refined observation conditioned on task and history.
file: `experiments/appworld/configs/context_opt/gpt-4.1_obs.yaml`
> obs_summarization_threshold: 256
file: `src/productive_agents/agents/memory.py`
> if not self.obs_optimizer.check_summarization_needed(observation):
>                 return observation
file: `experiments/appworld/prompts/context_opt/prompt_user.jinja`
> In the "Refined Observation", include only the information that is minimal but sufficient for the next steps.

### 3. technique: Compression-guideline optimization by contrast: run uncompressed baseline and compressed agent on the same tasks, collect tasks where baseline succeeded but compressed failed (or took more steps above a ratio), have an LLM find the first divergence and lost facts, then rewrite the compression prompt.
file: `experiments/prompt_optimizer/unified_update_history_prompt.py`
> Runs history regression analysis then immediately generates improved history
> prompt variants from the produced aggregated_history_regressions.json.
file: `experiments/prompt_optimizer/unified_update_history_prompt.py`
> if include_perf and step_ratio >= step_ratio_threshold and optimized_success:
>             perf_reg = True
>     if not perf_reg and (baseline_success and optimized_success):
>         return None
file: `experiments/prompt_optimizer/prompts/history_regression_prompt.jinja`
> 2. Identify the FIRST divergence point where the optimized trajectory meaningfully deviates from the successful & efficient baseline path.

### 4. technique: A second optimizer pass shortens the summary on tasks that still succeed, judging each summary item by whether the next session (i+1) actually used it, and emitting keep / drop rules with removal risk.
file: `experiments/prompt_optimizer/prompts/history_context_reducer_analysis_prompt.jinja`
> Goal: Propose precise, actionable edits that safely reduce the length of "OUTPUT_SUMMARY" of <<<OPTIMIZED_HISTORY>>> based on the given optimizer input (INPUT_PROMPT) and NEXT_SESSION info.
file: `experiments/prompt_optimizer/unified_compress_update_history_prompt.py`
> task_names = [t for t, rec in individual.items() if rec.get('success') is True and t in all_task_dirs]

### 5. idea: A summarization prompt for agent history should explicitly keep errors and failed attempts and all artifacts needed to resume, so the agent can continue with no loss and does not repeat mistakes.
file: `experiments/appworld/prompts/context_opt/prompt_history_v2.jinja`
> 3. Ensure agent can resume task with no loss of information.
> 4. Include key info from errors or failed attempts to prevent repeated mistakes.
> 5. Preserve all essential artifacts and data needed to complete the task.

### 6. instance: Built-in baselines for history management sit behind the same interface: discard all but the last k turns (k=5), or embed past turns and retrieve the top-n by cosine similarity to the latest turn. (unmeasured)
file: `src/productive_agents/agents/memory.py`
> # - discard: discard the previous turns and only keep the last k turns
>         # - retrieve: retrieve n turns from the history and only keep the last k turns
file: `experiments/smolagents/configs/context_opt/discard_history_keep5.yaml`
> baseline_strategy: "discard"
> preserve_last_k_turns: 5

### 7. instance: The authors left a dated note that feeding the prior history summary into the observation compressor made observation compression worse, and default it off; no numbers given. (unmeasured)
file: `src/productive_agents/agents/memory.py`
> #### 08/17: addition of previous history summary rather makes observation optimization worse.

### 8. instance: The compressor is distilled from the optimized frontier compressor's own logged calls into a LoRA on a 14B local model, then a second agent LoRA is stacked on it. (unmeasured)
file: `experiments/appworld/README.md`
> Train a **local model** (e.g., `Qwen3-14B`) to perform context compression.
file: `experiments/appworld/README.md`
> This stage builds on the compressor model, adding a second LoRA layer
> to teach higher-level **reasoning and action selection**.
