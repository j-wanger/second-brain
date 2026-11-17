---
repo: neulab__agent-data-protocol
url: https://github.com/neulab/agent-data-protocol
commit: 040a279b46b2388ae42b43449f8645b9781c7bf7
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CROSS_DATASET_CONSISTENCY_AUDIT.md, agents/openhands_sdk/README.md, agents/openhands_sdk/condensation_sft.py, agents/openhands_v0/std_to_sft.py, agents/openhands_v0/api.py, agents/openhands_v0/DATASETS.md, agents/openhands_v0/sft_quality_control.py, scripts/trim_web_observation.py, scripts/generate_thoughts_std.py]
---
Agent Data Protocol: a pipeline that converts dozens of heterogeneous agent-trajectory datasets (coding, SWE, web, tool use) into one interchange schema (ATIF), then into agent-specific SFT formats for OpenHands, SWE-agent and AgentLab.

## Items

### 1. idea: Normalize agent trajectories into one intermediate schema so each dataset needs one converter in and each agent one converter out
file: `README.md`
> sample_raw.json → raw_to_atif.py → sample_atif.json → atif_to_std.py → sample_std.json → agents/*/std_to_sft.py → sample_sft/<agent_name>.json
file: `AGENTS.md`
> - Put dataset-specific normalization in `raw_to_atif.py` or `atif_to_std.py`. Do not add dataset-local `std_to_sft.py` files.

### 2. technique: Dataset-specific APIs absent from the target agent's tool set are rendered as Python calls inside its generic code-execution tool (default execute_ipython_cell) after argument checks
file: `agents/openhands_v0/std_to_sft.py`
>         if (not browsergym_id or not is_web) and function_name in api_sigs:
>             if not api_env:
>                 # Default to 'execute_ipython_cell' if api_env is not specified
>                 api_env = "execute_ipython_cell"
>             if not verify_args(
>                 api_sigs[function_name]["required"], api_sigs[function_name]["optional"], arguments
>             ):
>                 if thought:
>                     return {"from": "gpt", "value": escape_function_call_patterns(thought.strip())}
>                 raise ValueError(f"Function call with wrong argument: {event}")
>             api_action = format_python_call(function_name, arguments)

### 3. technique: Condensation training data: replay each trajectory through the agent's LLM summarizing condenser; n condensations yield n+1 trajectory segments plus n condenser records (prompt plus generated summary)
file: `agents/openhands_sdk/README.md`
> `condensation_sft.py` replays standardized ADP trajectories through the same
> OpenHands SDK event builder and `LLMSummarizingCondenser` trigger logic. If a
> trajectory produces `n` condensations, the utility emits `n + 1` normal
> OpenHands SDK trajectory records interleaved with `n` condenser SFT records that
> include both the condensation prompt and the LLM-generated summary. This matches
> the condensed-history states the SDK would expose between condensation
> boundaries.
file: `agents/openhands_sdk/condensation_sft.py`
>         "prompt_token_count_before_condensation": prompt_token_count,
>         "forgotten_event_count": len(condensation.forgotten_event_ids),

### 4. technique: Web trajectories over 70000 chars are fit by blanking accessibility trees in earlier observations and trimming the last one by the overflow, with an inline trim notice
file: `scripts/trim_web_observation.py`
> def trim(conversation: list[dict], max_chars: int = 70000) -> list[dict]:
file: `scripts/trim_web_observation.py`
>         trim_notice = "\nTrimming prompt to meet context window limitations\n"
file: `scripts/trim_web_observation.py`
>         elif not i == len(steps) - 2 and is_observation(steps[i]):
>             steps[i]["value"] = trim_axtree(steps[i]["value"], 999999999)
>         elif i == len(steps) - 2:
>             steps[i]["value"] = trim_axtree(steps[i]["value"], total_length(steps) - max_chars)

### 5. technique: Tool-call steps with no reasoning get a synthesized one-sentence thought from o4-mini given history truncated to 500 chars per step, cached per trajectory and step
file: `scripts/generate_thoughts_std.py`
> Based on the history and current tool call, generate a concise reasoning sentence from the agent's perspective.
file: `scripts/generate_thoughts_std.py`
>         model="o4-mini",
file: `scripts/generate_thoughts_std.py`
>             lines.append(f"{step.source}: {message[:500]}")

### 6. technique: Function-call markup appearing in non-call text is HTML-escaped so SFT data never teaches calls in the wrong role
file: `agents/openhands_v0/std_to_sft.py`
> def escape_function_call_patterns(content: str) -> str:
>     return (
>         content.replace("<function=", "&lt;function=")
>         .replace("<function_calls>", "&lt;function_calls>")
>         .replace("<invoke name=", "&lt;invoke name=")
>     )
file: `AGENTS.md`
> **Critical**: Messages containing function call patterns MUST use `"from": "function_call"`, not `"from": "gpt"`, `"human"`, or any other role.

### 7. instance: Training-data conversion preserves failures and repeated actions, and never infers per-instance tool availability from tools used (unmeasured)
file: `AGENTS.md`
> - Only populate per-instance available tools when the source data explicitly specifies them. Do not fill it with all functions from `metadata.json`, and do not infer it merely from the tools used in the trajectory.
file: `AGENTS.md`
> - Preserve the raw trajectory semantics when converting: do not drop repeated actions, consecutive tool calls, observations, failures, rewards, or terminal states unless the PR explains and justifies the filtering.

### 8. finding: A manual audit of 56 datasets, each compared with three similar datasets, found real inconsistencies such as a dropped system prompt and unstructured tool calls
file: `CROSS_DATASET_CONSISTENCY_AUDIT.md`
> Scope: I audited the current 56 dataset directories in the repo, using a local
> inspection worktree that merged the open normalization PRs (#285-#303) plus the
> new Toucan and AlienKevin updates. Earlier reports cited 54 datasets, but the
> repo currently contains 56 after recent additions, so I included all 56.
>
> For each target dataset I picked three similar datasets by task family, manually
file: `CROSS_DATASET_CONSISTENCY_AUDIT.md`
> - `AlienKevin_SWE-ZERO-12M-trajectories`: inconsistent with comparable
>   SWE/terminal traces because it dropped a rich system prompt. Fixed in
>   PR #304 by preserving the system step.
> - `toucan_1_5m`: inconsistent with other function-calling datasets because it
>   had tool definitions and function observations but no structured tool calls.
limits: single manual audit dated 2026-07-05 on committed samples; run on a worktree with open normalization PRs merged; several datasets judged consistent only after fixture refresh PRs.
