---
repo: EuniAI__ContextBench
url: https://github.com/EuniAI/ContextBench
commit: 1436c28a8eb95496da4ea69ad458b9f8a8eb7d61
studied: 2026-11-16
files_read: [README.md, docs/process_trajectories.md, docs/source/metrics.rst, docs/source/leaderboard.rst, contextbench/metrics/compute.py, contextbench/agents/minisweagent/extract.py, contextbench/evaluate.py, agent-frameworks/mini-swe-agent/multi-poly-pro-verified/configs/swebench_context_aware.yaml, agent-frameworks/mini-swe-agent/multi-poly-pro-verified/agents/context_aware.py, docs/source/pipeline.rst, docs/source/datasets.rst, docs/source/evaluation.rst, docs/agents.md, docs/source/agents.rst, docs/run_agent_on_contextbench.md, agent-frameworks/swe-agent/verified/LOCAL_CHANGES.md, agent-frameworks/openhands/multi/LOCAL_CHANGES.md, agent-frameworks/prometheus/prometheus/docs/Evaluation-log.md, agent-frameworks/prometheus/prometheus/docs/Multi-Agent-Architecture.md, agent-frameworks/agentless/classification/README.md, agent-frameworks/mini-swe-agent/multi-poly-pro-verified/configs/swebench_following_context.yaml, agent-frameworks/swe-agent/multi/config/azure_gpt5_context.yaml, contextbench/parsers/gold.py, contextbench/extractors/treesitter.py, contextbench/agents/sweagent/extract.py]
deepened: 2026-11-16
---
A benchmark and evaluation harness that scores how coding agents retrieve code context during issue resolution, comparing the files, symbols and line spans an agent viewed (per step) and declared as used against human-annotated gold context, alongside end-to-end Pass@1.

## Items

### 1. idea: Evaluate an agent's context retrieval as a process, with intermediate gold-context metrics, not only final task success
file: `README.md`
> LLM-based coding agents have shown strong performance on automated issue resolution benchmarks, yet existing evaluations largely focus on final task success, providing limited insight into how agents retrieve and use code context during problem solving.
file: `README.md`
> ContextBench augments existing end-to-end benchmarks with intermediate gold-context metrics that unbox the issue-resolution process. These contexts offer valuable intermediate signals for guiding LLM reasoning in software tasks.

### 2. finding: On the 500-instance Verified split, agents trade recall for precision: Prometheus file coverage 0.799 at precision 0.346, Agentless 0.656/0.398, SWE-Agent 0.576/0.496
file: `docs/source/leaderboard.rst`
> Top-performing systems on the ContextBench Verified benchmark (500 instances):
file: `docs/source/leaderboard.rst`
>    * - Prometheus
>      - 0.799
>      - 0.346
>      - 0.716
>      - 0.255
>      - 0.598
>      - 0.422
>    * - Agentless
>      - 0.656
>      - 0.398
>      - 0.357
>      - 0.393
>      - 0.056
>      - 0.000
>    * - SWE-Agent
>      - 0.576
>      - 0.496
>      - 0.436
>      - 0.233
>      - 0.563
>      - 0.094
file: `docs/source/leaderboard.rst`
> LLMs consistently favor **recall over precision**, retrieving broad context at the cost of including irrelevant code. This suggests a need for better filtering mechanisms.
limits: columns are File Cov., File Prec., Symbol Cov., Symbol Prec., AUC-Cov, Redundancy; backbone models per agent not stated in this table; the README says the full study covers 1,136 tasks, four frontier LLMs and five agents, but the repo shows only this excerpt of results (the rest is in the paper/leaderboard image)

### 3. finding: With Mini SWE-agent, backbone choice moves Pass@1 from 36.4% (Gemini 2.5 Pro) to 53.0% (Claude Sonnet 4.5) while context F1 stays in a narrow 0.311 to 0.344 band; authors read scaffolding as giving only marginal retrieval gains
file: `docs/source/leaderboard.rst`
> Performance of different LLM backbones (using Mini SWE-agent):
file: `docs/source/leaderboard.rst`
>    * - Claude Sonnet 4.5
>      - 53.0%
>      - 0.344
file: `docs/source/leaderboard.rst`
>    * - GPT-5
>      - 47.2%
>      - 0.312
file: `docs/source/leaderboard.rst`
>    * - Devstral 2
>      - 40.2%
>      - 0.332
file: `docs/source/leaderboard.rst`
>    * - Gemini 2.5 Pro
>      - 36.4%
>      - 0.311
file: `docs/source/leaderboard.rst`
> Sophisticated agent scaffolding yields only **marginal gains** in context retrieval compared to raw LLM capabilities. The backbone model choice has a much larger impact than agent architecture.
limits: split not stated for the backbone table; no trial counts or seeds stated; the "explored vs utilized" gap is asserted in the docs without numbers in the repo

### 4. technique: Trajectory metrics: per-step cumulative coverage averaged over steps (AUC-Coverage) and redundancy as 1 minus union size over summed per-step view sizes, at file, symbol, span and line granularity
file: `contextbench/metrics/compute.py`
>     # AUC (average coverage across steps)
>     auc_file = sum(s["coverage"]["file"] for s in per_step_metrics) / T
file: `contextbench/metrics/compute.py`
>     # Redundancy
>     red_file = 1 - len(union_files) / sum_files if sum_files > 0 else 0.0

### 5. technique: To separate explored from utilized context, the agent is intercepted at submission and asked for a machine-parseable PATCH_CONTEXT list of file paths and line ranges used for the patch; only that block counts as final context
file: `agent-frameworks/mini-swe-agent/multi-poly-pro-verified/agents/context_aware.py`
>         # Agent wants to submit
>         if not self.context_requested:
>             # First time: request context
>             self.context_requested = True
>             raise ContextRequested(
file: `agent-frameworks/mini-swe-agent/multi-poly-pro-verified/configs/swebench_context_aware.yaml`
>     **CRITICAL:** Provide ONLY file paths and line ranges (no code snippets, no explanations) within <PATCH_CONTEXT> tags.
file: `contextbench/agents/minisweagent/extract.py`
> - Steps: extract only from `<explore_context> ... </explore_context>` blocks.
> - Final: extract only from `<PATCH_CONTEXT> ... </PATCH_CONTEXT>` blocks.

### 6. technique: When an agent emits no explicit context blocks, viewed context is reconstructed from its bash commands (sed -n ranges, cat, grep), recording spans only for explicit line ranges to avoid whole-file over-counting
file: `contextbench/agents/minisweagent/extract.py`
>                 # Safety: only record spans when an explicit line range is present.
>                 # This avoids accidental "whole file" spans causing symbol explosions.

### 7. technique: Tool observations over 10000 characters are replaced by a warning telling the agent to use a narrower command, plus the first 5000 characters and an elided-character count
file: `agent-frameworks/mini-swe-agent/multi-poly-pro-verified/configs/swebench_context_aware.yaml`
>     {% if output.output | length < 10000 -%}
file: `agent-frameworks/mini-swe-agent/multi-poly-pro-verified/configs/swebench_context_aware.yaml`
>     {%- set elided_chars = output.output | length - 10000 -%}
>     <output_head>
>     {{ output.output[:5000] }}
>     </output_head>

### 8. finding: In the vendored Prometheus agent's own log, a version "with Athena" resolved 70.00% of 50 SWE-bench-verified-lite instances at $200.79 versus 56.00% at $367.73 without; a "context retrieval improved" version raised Verified from 33.00% to 38.4%
file: `agent-frameworks/prometheus/prometheus/docs/Evaluation-log.md`
> | 2025-08-09 | Zhaoyang    | v1.0                 | SWE-Bench Verified                | 500       | Devstral Medium 2507 | 33.00%        | -        |                                    |
> | 2025-08-11 | Yue Pan     | v1.1                 | SWE-Bench Verified                | 500       | Devstral Medium 2507 | 38.4%         | -        |                                    |
> | 2025-11-06 | Yue Pan     | v1.3(with Athena)    | dcloud347/SWE-bench_verified_lite | 50        | GPT-5 + gpt-4o       | 70.00%        | $200.79  |                                    |
> | 2025-11-06 | Yue Pan     | v1.3(without Athena) | dcloud347/SWE-bench_verified_lite | 50        | GPT-5 + gpt-4o       | 56.00%        | $367.73  |                                    |
file: `agent-frameworks/prometheus/prometheus/docs/Evaluation-log.md`
> | 2025-07-31 | Yue Pan     | v1.1                 | SWE-Bench Lite                    | 300       | GPT-4o               | 30.00%        | $1569.73 | context retrieval improved version |
limits: a log vendored from the Prometheus project, not a ContextBench result; "Athena" is not described anywhere in the repo; single runs, no seeds; the v1.0 and v1.1 Verified runs were executed by different people

### 9. instance: Prometheus centralises context gathering in one retrieval agent that every other agent calls, which turns natural-language queries into knowledge-graph queries and refines and retries for 2-4 loops when context is insufficient (unmeasured)
file: `agent-frameworks/prometheus/prometheus/docs/Multi-Agent-Architecture.md`
> 1. Converts natural language query to knowledge graph query
> 2. Uses LLM with graph traversal tools to find relevant context
> 3. Selects and extracts useful code snippets
> 4. Optionally refines query and retries if context is insufficient
> 5. Returns structured context (code, AST nodes, documentation)
file: `agent-frameworks/prometheus/prometheus/docs/Multi-Agent-Architecture.md`
> - Iterative query refinement (2-4 loops)
> - Tool-augmented LLM with Neo4j access
> - Traverses file hierarchy, AST structure, and text chunks
>
> **Used By**: All other agents for context gathering

### 10. instance: Benchmark tasks are filtered to drop those whose issue text already contains the exact patch, a misleading solution, or too little information to solve (unmeasured)
file: `agent-frameworks/agentless/classification/README.md`
> Note: we filter out the problems that contain the exact patch in the problem description, misleading solutions, or do not provide enough information in the original issue description.
