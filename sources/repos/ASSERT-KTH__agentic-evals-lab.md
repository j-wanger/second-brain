---
repo: ASSERT-KTH__agentic-evals-lab
url: https://github.com/ASSERT-KTH/agentic-evals-lab
commit: e1036f686e59c9e8bb48e7e3640bd7b888120d8d
studied: 2026-11-16
files_read: [README.md, docs/AGENT_RL_INTEGRATION.md, docs/DIARY.md, docs/PAPER.md, docs/PROJECT.md, benchmarks/README.md, src/train_grpo.py, src/rewards/diff.py, src/rewards/terminal.py, src/agents/nano_agent.py, src/curate_sft_data.py, src/conf/curation_config.yaml]
---
Research framework (companion to "On Randomness in Agentic Evals") for GRPO/SFT training of LLMs inside a coding-agent scaffold on SWE-Gym, with agent inference and SWE-bench evaluation. The repo itself reports no benchmark numbers; the paper's results live elsewhere.

## Items

### 1. technique: Repo-repair reward is per-file SequenceMatcher similarity to the oracle diff, divided by max(oracle files, generated files) so an agent cannot earn reward by touching many files.
file: `src/rewards/diff.py`
> # Normalize by number of oracle files to prevent reward hacking
>         denom = max(len(oracle_files), len(gen_files)) or 1  # so the agent cannot touch many files to get rewards / if it touches few but should touch many it should also get lower rewards
>         scores.append(sum(file_scores) / denom)

### 2. technique: Process-shaping rewards score shell habits in the agent trajectory (ls within first 2 successful commands +0.3, search within first 10 +0.4, sed/head/tail +0.3); the training config leaves this shaping commented out and uses diff similarity alone.
file: `src/rewards/terminal.py`
> - +0.3 if ls appears within the first 2 successful shell commands
>     - +0.4 if one of {rg, grep, find} appears within the first 10 successful shell commands
>     - +0.3 if one of {sed, head, tail} appears anywhere among successful shell commands
file: `src/train_grpo.py`
>             unified_diff_similarity_reward_func,    # primary objective
>             # terminal_debugging_habits_reward_func,  # small, continuous shaping to avoid collapse

### 3. instance: Tool outputs are masked out of the RL loss so the policy trains only on its own tool-call and reasoning tokens, since tool results are "unknowable" to it; exposed as a config flag defaulting to off. (unmeasured)
file: `docs/DIARY.md`
> - [x] Mask out tool output
>   - The results of the tool outputs or "unknowable". We should be training on the *tool calling* tokens and "thinking" 
file: `src/train_grpo.py`
>     # whether to mask tool responses in the loss
>     mask_tool_responses: bool = False

### 4. instance: Existing agent scaffolds are put inside the RL loop by serving the policy behind an OpenAI-compatible vLLM endpoint with live weight sync, instead of hand-building context for single generate() calls. (unmeasured)
file: `docs/AGENT_RL_INTEGRATION.md`
> Rather than building ad-hoc scaffolding from scratch, integrating existing coding agents like Aider directly into the training loop is more efficient. These agents already support rich workflows such as repo mapping, diff parsing, and iterative interaction—and they use the OpenAI API interface.

### 5. finding: With more than 8 concurrent agent requests to one vLLM server, the model failed tool calls more often and degraded in coherence; 4 was fine and 8 was later judged to work.
file: `docs/DIARY.md`
> - [x] Find out why 4 concurrent requests to VLLM is fine but >8 is massively unreliable
>   - Model fails tool calls more frequently
>   - Not a literal threading error, I've seen that before and it looks way different
>   - The model is roughly coherent, but like -50 iq
>   - Post: 8 works fine, ignore this unless unavoidable
limits: informal diary observation; no run count, model or vLLM version stated for this entry; cause not identified.

### 6. instance: Structured tool-call logs are kept so token-expensive commands (cat) can be penalized and token-efficient ones (rg) rewarded downstream in training. (unmeasured)
file: `docs/DIARY.md`
> - [x] Make a strucured tool call log
>   - Could be useful to penalize commands downstream during training
>   - like cat (token expensive and "narrow) and reward rg (token efficient)
