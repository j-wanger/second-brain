---
repo: icip-cas__LiveMCPBench
url: https://github.com/icip-cas/LiveMCPBench
commit: 36a51a1065dda49c1e503b87edf33a1e0b331a74
studied: 2026-11-16
files_read: [README.md, tools/LiveMCPTool/readme.md, baseline/mcp_copilot/server.py, baseline/mcp_copilot/router.py, baseline/mcp_copilot/matcher.py, baseline/mcp_copilot/arg_generation.py, baseline/run_conversation.py, evaluator/llm_as_judge_baseline.py, evaluator/human_agreement.py, evaluator/stat_success_rate.py, evaluator/scripts/run_baseline.sh, evaluator/scripts/ablation_evaluator.sh, evaluator/scripts/ablation_evaluator_autokey.sh, evaluator/output/human_agreement_claude-sonnet-4-20250514_Qwen3-Embedding-0.6B.csv, evaluator/output/deepseek_deepseek-chat-v3-0324/success_rate.csv, annotated_data/all_annotations.json, .env_template]
---
A benchmark of 95 real-world tasks for agents that must find and use tools from a large pool of live MCP servers, plus a baseline "MCP Copilot" agent that exposes only two meta-tools (route, execute) and an LLM-as-judge evaluator checked against human labels.

## Items

### 1. technique: Agent sees only two meta-tools, route and execute-tool; route takes a query with explicit server and tool descriptions inside a tag, and returns top matching tools with their input schemas.
file: `baseline/mcp_copilot/server.py`
> Query (string, required): The input query must contain a <tool_assistant> tag with server and tool descriptions, for example: 
>         <tool_assistant>
>         server: ... # Platform/permission domain
>         tool: ... # Operation type + target
>         </tool_assistant>
file: `baseline/run_conversation.py`
> You are an agent designed to assist users with daily tasks by using external tools. You have access to two tools: a retrieval tool and an execution tool. The retrieval tool allows you to search a large toolset for relevant tools, and the execution tool lets you invoke the tools you retrieved. Whenever possible, you should use these tools to get accurate, up-to-date information and to perform file operations.

### 2. technique: Two-stage embedding tool retrieval: rank servers by max similarity to description or LLM-written summary, keep top 5, then score tools by server_score*tool_score*max(both), return top 3.
file: `baseline/mcp_copilot/matcher.py`
> final_score = max(desc_similarity, summary_similarity)
file: `baseline/mcp_copilot/matcher.py`
>                 final_score = (server_score * tool_similarity) * max(
>                     server_score, tool_similarity
>                 )
file: `baseline/mcp_copilot/router.py`
>             top_servers=int(os.getenv("TOP_SERVERS", 5)),
>             top_tools=int(os.getenv("TOP_TOOLS", 3)),

### 3. technique: Server index is enriched offline by an LLM that writes a concise summary of each server from its description and tool list; the summary is embedded alongside the raw description.
file: `baseline/mcp_copilot/arg_generation.py`
> You are an expert AI technical writer. Based on the following information about an MCP server, please generate a concise and accurate summary of its core purpose and capabilities.
file: `baseline/mcp_copilot/arg_generation.py`
>                     "server_summary": self._get_embedding(server_summary),

### 4. technique: Every tool result is stringified and cut to its first 10000 characters before entering context (parameter named max_tool_tokens but slices characters); each tool call has a 300 s timeout that reconnects the server.
file: `baseline/run_conversation.py`
>         max_tool_tokens: int = 10000,
file: `baseline/run_conversation.py`
>                         result = str(result)
>                         result = result[:max_tool_tokens]
file: `baseline/run_conversation.py`
>                                 session.call_tool(tool_name, tool_args), timeout=300

### 5. technique: LLM judge receives task, key points (human-annotated steps, or LLM-extracted when auto), final response, tool-call history and descriptions of the tools called; it must fail answers drawn from internal knowledge rather than tool output.
file: `evaluator/llm_as_judge_baseline.py`
> 1. You must carefully check whether the information (e.g. the coordinates of the addresses) comes from the tool call, if the agent get it from the internal knowledge, it should be considered failed.
> 2: Some tasks require to create files to be considered successful.
file: `evaluator/llm_as_judge_baseline.py`
>             if not args.auto_key_points:
>                 steps = entry["Annotator Metadata"]["Steps"]
>             else:
>                 steps = None

### 6. finding: On Claude Sonnet 4 trajectories, humans judged 70.53% success; judge agreement with humans ranged from 85.26 (gpt-4.1-mini) down to 58.95 (deepseek-r1-0528), with Claude Opus 4 at 68.42 as judge.
file: `evaluator/output/human_agreement_claude-sonnet-4-20250514_Qwen3-Embedding-0.6B.csv`
> human,100.0,70.53
> openai_gpt-4.1-mini,85.26,81.05
file: `evaluator/output/human_agreement_claude-sonnet-4-20250514_Qwen3-Embedding-0.6B.csv`
> claude-opus-4-20250514,68.42,55.79
> deepseek_deepseek-r1-0528,58.95,35.79
file: `evaluator/scripts/ablation_evaluator.sh`
> trajectory_path="./baseline/output/claude-sonnet-4-20250514_Qwen3-Embedding-0.6B.json"
limits: one agent's trajectories (claude-sonnet-4 with Qwen3-Embedding-0.6B retrieval) over the 95 annotated tasks; one judge run per model, no repeats stated; judges given human-annotated key points (non-auto mode); stronger agent models were not the most human-aligned judges, and most judges over-reported success relative to humans (e.g. gpt-4.1-mini 81.05 vs 70.53).

### 7. finding: With DeepSeek-V3 as judge, Claude Sonnet 4 led at 78.95% overall success, Claude Opus 4 70.53%, and GPT-4.1 lowest at 38.95% using the same two-tool retrieval scaffold.
file: `evaluator/output/deepseek_deepseek-chat-v3-0324/success_rate.csv`
> claude-sonnet-4-20250514_Qwen3-Embedding-0.6B	90.32	64.29	75.0	80.0	78.57	66.67	78.95
> claude-opus-4-20250514_Qwen3-Embedding-0.6B	80.65	64.29	66.67	86.67	64.29	33.33	70.53
file: `evaluator/output/deepseek_deepseek-chat-v3-0324/success_rate.csv`
> openai_gpt-4.1_Qwen3-Embedding-0.6B	51.61	28.57	25.0	46.67	35.71	22.22	38.95
limits: single judge (deepseek-chat-v3-0324), whose human agreement on Sonnet trajectories was 81.05% and which reports 78.95% success there vs 70.53% human; 95 tasks, single run per model; one retrieval embedding model; live MCP servers so results can drift.
