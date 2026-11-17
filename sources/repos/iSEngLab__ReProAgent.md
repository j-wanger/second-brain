---
repo: iSEngLab__ReProAgent
url: https://github.com/iSEngLab/ReProAgent
commit: 99b112b9e1de88a451d24e273121f8bceaf3c8b4
studied: 2026-11-16
files_read: [README.md, src/config.py, src/planner.py, src/generator.py, src/execution_review_agent.py, src/context_manager.py, src/context_compressor.py, src/token_tracker.py, src/tools/common.py, src/prompt_template.py, outputs_gpt_5_mini/ReProAgent.repro_agent_gpt_5_mini_lite.json, outputs_gpt_5_mini/ReProAgent.repro_agent_gpt_5_mini_verified.json]
---
A multi-stage LangGraph agent that writes bug-reproduction tests from issue reports for SWT-bench. Its stages are bug localization, root-cause analysis, test hints, then test generation, which loops on execution feedback and an LLM review.

## Items

### 1. finding: With GPT-5-mini, the tests reproduced 156 of 267 SWT-bench Lite instances (mean coverage delta 0.6523973084424328) and 303 of 431 SWT-bench Verified instances.
file: `outputs_gpt_5_mini/ReProAgent.repro_agent_gpt_5_mini_lite.json`
>     "total_instances": 267,
>     "completed_instances": 261,
>     "resolved_instances": 156,
>     "unresolved_instances": 111,
>     "error_instances": 0,
>     "Mean coverage": 0.77366232148478,
>     "Mean coverage delta": 0.6523973084424328,
file: `outputs_gpt_5_mini/ReProAgent.repro_agent_gpt_5_mini_verified.json`
>     "total_instances": 431,
>     "completed_instances": 0,
>     "resolved_instances": 303,
limits: none stated. One model (gpt-5-mini) and one run. The repo has ablation flags but reports no ablation numbers or baselines. On Lite only 261 of 267 instances completed.

### 2. technique: Tool output is cut by head-and-tail truncation with a marker giving the omitted count. stderr gets up to 25% of the budget (max_chars // 4) because errors matter more. The default budget is 5000 chars, and the reviewer uses 3000.
file: `src/tools/common.py`
>     # Reserve space for stderr (errors are more important)
>     # Allocate up to 25% of max_chars for stderr, but no more than actual stderr length
>     stderr_reserved = min(len(stderr), max_chars // 4)
>     stdout_limit = max_chars - stderr_reserved
file: `src/tools/common.py`
> def truncate_output(stdout: str, stderr: str, max_chars: int = 5000) -> tuple[str, str, bool]:
file: `src/execution_review_agent.py`
>         truncated_stdout, truncated_stderr, _ = truncate_output(stdout, stderr, max_chars=3000)

### 3. technique: A layered verifier for generated reproduction tests. A passing test counts as failure, decided by rule with no LLM call (the bug is still present). Only FAILED or ERROR results go to an LLM reviewer. Unparseable reviews default to regenerating the test. The loop is capped at 20 feedback rounds.
file: `src/execution_review_agent.py`
>             if not status_map or all(v in ("PASSED", "SKIPPED") for v in status_map.values()):
>                 result = self._handle_passed_tests(status_map, stdout, stderr)
file: `src/execution_review_agent.py`
>                     f"Defaulting to test regeneration for safety."
file: `src/config.py`
> MAX_FEEDBACK_TIMES = 20  # 反馈迭代最大次数

### 4. technique: Stages hand off structured results, not conversation history. Suspicious locations, root-cause JSON and hints are rendered as headed markdown sections and passed into the generator subgraph's fresh input.
file: `src/planner.py`
>         root_cause = "\n\n### Root Cause Analysis\n" + json.dumps(root_cause, indent=2, ensure_ascii=False)
file: `src/planner.py`
>         "suspicious_locations": get_suspicious_locations(state.get("bug_locations", {})),  # 传递可疑位置信息

### 5. instance: The README lists context compression, and the code has an LLM summarizer triggered at 256000 tokens. Its graph nodes are commented out in both planner and generator, so the shipped pipeline does not compress (unmeasured).
file: `README.md`
> │   ├── context_manager.py        # Context compression and management
file: `src/config.py`
> MAX_CONTEXT_TOKENS = 256000  # 触发压缩的token阈值 (240k tokens, 留出16k缓冲)
file: `src/planner.py`
> # graph_builder.add_node("contextCompressor", context_compressor)
file: `src/generator.py`
> #     "contextCompressor", compression_checker,
