---
repo: TsinghuaISE__CoACT
url: https://github.com/TsinghuaISE/CoACT
commit: b545e55bc56b2b7a39bfd9d6e969bfe3c16b48c2
studied: 2026-11-16
files_read: [README.md, config/config.yaml, src/config/prompts.py, src/compression/anchor_reward.py, src/compression/rollout_selection.py, src/compression/compression_filter.py, src/compression/output_parser.py, src/reward/length_reward.py, src/agent/context_focus_litellm_model.py, src/eval/compressing_agent.py, src/eval/metrics.py]
---
Research code for CoACT, a small trained model that compresses each tool observation of a coding agent before it enters the agent's context, trained so the agent's next action stays the same as with the raw observation; evaluated on SWE-bench Verified with mini-swe-agent.

## Items

### 1. finding: Tool observations are the largest share of a coding agent's token spend: 45.7% of total tokens on SWE-bench Verified and up to 67.8% on Terminal-Bench
file: `README.md`
> LLM-based coding agents solve software-engineering tasks through iterative interaction with a development environment. At each step, the agent issues an action, receives an observation, and appends that observation to its context. As this loop continues, observations accumulate quickly and become a major source of inference cost: in our analysis, observation tokens account for **45.7%** of total token consumption on SWE-bench Verified and up to **67.8%** on Terminal-Bench.
limits: none stated (models and run counts not given in the README).

### 2. idea: Judge an observation compressor by next-action preservation: if the compressed observation leads the agent to the same next action as the raw one, the needed information survived; this is a dense per-step proxy for sparse end-of-task pass@1
file: `README.md`
> CoACT therefore uses **next-action preservation (NAP)** as a practical proxy. If replacing a raw observation with a compressed one induces the same next action, the compression likely preserves the information needed for the agent to continue solving the task. NAP is cheap enough to evaluate at each step and dense enough to guide compressor training.

### 3. technique: Training data selection: a teacher samples 8 compressions per step; each is scored by similarity of the agent's resulting action to 8 anchor actions sampled at temperature 0.7 on the raw context (top-3 mean); candidates below 0.6 are dropped and the 4 shortest kept
file: `config/config.yaml`
>     num_samples: 8                      # Number of outputs to sample per step
>     select_top_k: 4                     # Among action-passing candidates, keep the k shortest
>                                         # (highest length_reward) per step.
>     min_similarity: 0.6                 # action_reward quality gate (behavior-preservation floor)
file: `config/config.yaml`
>     anchor_num_samples: 8               # K agent samples on the uncompressed context per step,
>                                         # used as the anchor set when scoring action_reward
>                                         # (in-pipeline for both off-policy and DAGGER prep).
>     anchor_temperature: 0.7             # Sampling temp for anchor-set agent calls; must be > 0
file: `src/compression/anchor_reward.py`
>     if aggregator.kind == "top3":
>         return statistics.mean(sorted(sims, reverse=True)[: min(3, len(sims))])

### 4. technique: When no compression candidate preserves the next action, the step gets a synthetic "unchanged" training target, so the compressor learns to leave hard observations alone
file: `src/compression/rollout_selection.py`
>     The fallback teaches the compressor to leave the output alone when the
>     signal (CFQ, tool output) is too weak for any compression to preserve agent
>     behavior. Picks the highest-action_reward member as the carrier so group
>     metadata stays consistent.

### 5. technique: The agent states what it needs from each command in an optional context_focus_question tool argument that steers compression; omitting it returns the full uncompressed output as a recovery path
file: `src/agent/context_focus_litellm_model.py`
>                 "context_focus_question": {
>                     "type": "string",
>                     "description": (
>                         "Describe the specific information you need from this command's "
>                         "output. The output will be compressed to keep only the relevant "
>                         "parts. Be precise: e.g. 'find the validate() method signature "
>                         "and what exception it raises' instead of 'read the file'. "
>                         "Omit this field to receive the full uncompressed output when a "
>                         "previous compressed result was missing details you need."

### 6. technique: Code outputs are compressed by listing omit line ranges with short summaries rather than rewriting; kept lines stay verbatim and omitted spans become "(compressed N lines: summary)" markers
file: `src/config/prompts.py`
> - `"content"` must be a non-empty JSON array of sorted, non-overlapping omit ranges within Original Tool Output.
> - Entry format: `"N:summary"` or `"N-M:summary"`. Lines not covered by omit ranges are kept verbatim for the agent.
file: `src/compression/output_parser.py`
>                 result_lines.append(f"(compressed {line_count} lines: {entry.summary})")

### 7. technique: Tool outputs at or under 512 tokens skip compression entirely
file: `config/config.yaml`
>     skip_compression_max_tokens: 512
file: `src/compression/compression_filter.py`
>         if self.count_tokens(tool_output_str) <= self.skip_compression_max_tokens:

### 8. idea: Compress each new observation once before it enters the trajectory, rather than rewriting history, so the prompt prefix stays stable and KV-cache reuse is kept
file: `README.md`
> The selected examples are used for offline bootstrap and online alignment. During deployment, only the trained compressor is inserted into the agent workflow, so CoACT shortens each new observation before it enters the trajectory while preserving valuable prefix KV-cache reuse.

### 9. finding: NAP-trained compression cut average total tokens 33.0% across three agent models on SWE-bench Verified; for Qwen3.5-35B-A3B, 3.795M to 2.428M tokens per instance with pass@1 57.0% to 60.5%
file: `README.md`
> On SWE-bench Verified, CoACT reduces average total token consumption by **33.0%** across three agentic models while keeping task-solving effectiveness close to the uncompressed agent. For Qwen3.5-35B-A3B, CoACT reduces total tokens from **3.795M** to **2.428M** per instance and improves pass@1 from **57.0%** to **60.5%**.
limits: none stated in the repo text (number of runs and seeds not given); compressor is Qwen3.5-4B, scaffold mini-swe-agent, bash-only.

### 10. finding: A compressor trained on one agent's trajectories transfers to another: with Deepseek-v4-Pro, the Qwen-trained compressor got 74.5% pass@1 at 0.863M tokens vs 75.0% at 0.868M for the Deepseek-trained one
file: `README.md`
> Our cross-agent generalization experiments show that compressors trained from different agentic models achieve similar performance when transferred across agents. For example, when evaluated with Deepseek-v4-Pro, the compressor trained from Qwen3.5-35B-A3B trajectories achieves **74.5% pass@1** with **0.863M total tokens** per instance, close to **75.0% pass@1** and **0.868M total tokens** for the compressor trained from Deepseek-v4-Pro trajectories.
limits: none stated (single example pair shown; runs and seeds not given).
