---
repo: R-Suresh__ToolChoiceConfusion
url: https://github.com/R-Suresh/ToolChoiceConfusion
commit: 25846d60cbcf1f3b26ee06616a9db6e438a85b19
studied: 2026-11-16
files_read: [README.md, REPRODUCIBILITY.md, reproducibility/run_config_main.json, reproducibility/environment.md, code/scaledExperiment.py, results/summary_aggregate.csv, results/summary_by_model_method.csv, tables/summary_aggregate.tex]
---
Reproducibility package for a paper on "tool choice confusion": how many tools an LLM agent is shown per step affects wrong-tool calls, premature risky actions and tokens, comparing six tool-exposure filters on a synthetic 102-task, 100-tool mock benchmark via Amazon Bedrock.

## Items

### 1. idea: Showing an agent a bigger tool menu can lower reliability: plausible but causally unnecessary tools draw wrong-tool calls and premature actions and cost tokens, so expose only the tools the current state needs.
file: `README.md`
> Large language model agents increasingly rely on external tools. However, exposing a model to a larger tool menu can reduce reliability by increasing wrong-tool calls, premature actions, and token cost.
file: `README.md`
> This repository studies **ToolChoiceConfusion**: the failure mode where semantically plausible but causally unnecessary tools distract an LLM agent during multi-step tool use.

### 2. technique: Causal minimal tool filtering: each tool declares `requires`/`produces` state keys; a BFS over known state finds the shortest tool path to the goal keys, and only the first tool on that path is exposed to the model each step.
file: `code/scaledExperiment.py`
> def filter_cmtf(
>     tools: List[Dict[str, Any]],
>     state: Dict[str, Any],
>     goal_state: List[str],
>     task: Dict[str, Any],
> ) -> List[Dict[str, Any]]:
>     path = find_minimal_causal_path(tools, state, goal_state)
> 
>     if not path:
>         return []
> 
>     next_tool_name = path[0]
>     return [t for t in tools if t["name"] == next_tool_name]
file: `code/scaledExperiment.py`
>         for tool in tools:
>             requires = set(tool["requires"])
>             produces = set(tool["produces"])
> 
>             if not requires.issubset(set(known)):
>                 continue

### 3. technique: Premature-action metric for agent evals: a call counts as premature when its action type is write, delete or send and its required inputs are not yet in the state before the call.
file: `code/scaledExperiment.py`
>     risky_actions = {"write", "delete", "send"}
> 
>     if tool["action_type"] not in risky_actions:
>         return False
> 
>     return not set(tool["requires"]).issubset(set(state_before.keys()))

### 4. finding: Across 408 task runs, exposing all 100 tools gave 0.83 success, 1.25 wrong-tool calls and 24569.38 tokens per task; CMTF (1.00 tool per step) gave 0.99 success, 0.01 wrong and 2404.97 tokens; keyword top-5 retrieval did worst at 0.61.
file: `tables/summary_aggregate.tex`
> method & success & wrong & premature & tools_per_step & tokens \\
> \midrule
> all_tools & 0.83 & 1.25 & 0.03 & 100.00 & 24569.38 \\
> keyword_top_5 & 0.61 & 2.36 & 0.03 & 5.00 & 4407.23 \\
> keyword_top_10 & 0.72 & 1.93 & 0.06 & 10.00 & 5039.32 \\
> state_aware & 0.65 & 1.98 & 0.00 & 5.73 & 4354.03 \\
> full_causal_path & 0.99 & 0.03 & 0.01 & 1.90 & 2554.91 \\
> cmtf & 0.99 & 0.01 & 0.00 & 1.00 & 2404.97 \\
file: `results/summary_aggregate.csv`
> all_tools,408,0.8284313725490197,1.2524509803921569,0.02696078431372549,100.0,24569.38480392157,3.1004901960784315
file: `code/scaledExperiment.py`
> # Add synthetic distractor tools to scale the registry to ~100 tools.
> # These tools are intentionally plausible but not causally required by the benchmark tasks.
limits: 102 synthetic tasks (calendar, email, file) x 4 models = 408, one run each at temperature 0.0, mock tool outputs, max 6 steps; 52 of the 100 tools are templated distractors. Not stated by the source but visible in code: CMTF and full_causal_path compute the path from hand-declared requires/produces graphs that match the gold chains, so they act close to an oracle and CMTF leaves the model one tool to pick. The model list in run_config_main.json (nova-lite-v1, claude-3-haiku, claude-3-sonnet) differs from the models in the results CSVs (nova-2-lite, nova-2-pro-preview, claude-3-5-haiku, claude-sonnet-4).

### 5. finding: Per model, keyword retrieval did not help: claude-3-5-haiku succeeded 0.4803921568627451 with all 100 tools, 0.37254901960784315 with keyword top-5, 0.9411764705882353 with CMTF; claude-sonnet-4 fell from 1.0 to 0.5882352941176471 with keyword top-5.
file: `results/summary_by_model_method.csv`
> us.anthropic.claude-3-5-haiku-20241022-v1:0,all_tools,102,0.4803921568627451,2.6176470588235294,0.0,100.0,35762.333333333336,4.03921568627451
> us.anthropic.claude-3-5-haiku-20241022-v1:0,keyword_top_5,102,0.37254901960784315,3.3627450980392157,0.0,5.0,4228.813725490196,4.46078431372549
file: `results/summary_by_model_method.csv`
> us.anthropic.claude-3-5-haiku-20241022-v1:0,cmtf,102,0.9411764705882353,0.058823529411764705,0.0,1.0,1689.1764705882354,2.715686274509804
> us.anthropic.claude-sonnet-4-20250514-v1:0,all_tools,102,1.0,0.13725490196078433,0.0,100.0,24858.28431372549,2.784313725490196
> us.anthropic.claude-sonnet-4-20250514-v1:0,keyword_top_5,102,0.5882352941176471,2.215686274509804,0.0,5.0,4155.264705882353,4.166666666666667
limits: 102 tasks per model-method, one run each, temperature 0.0, synthetic mock environment; keyword top-k scores lexical overlap of query/state with tool name and description, so a dropped gold tool cannot be called at all. Same oracle-like caveat for CMTF as item 4.
