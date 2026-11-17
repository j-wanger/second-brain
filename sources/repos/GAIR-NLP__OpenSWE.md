---
repo: GAIR-NLP__OpenSWE
url: https://github.com/GAIR-NLP/OpenSWE
commit: c2294ce55b9eda60078ca6e69123f21705883bd4
studied: 2026-11-16
files_read: [README.md, app/agents/agents_manager.py, app/agents/agent.py, app/agents/test_analysis_agent/test_analysis_agent.py, app/agents/test_analysis_agent/test_analysis_utils.py, app/agents/context_retrieval_agent/context_retrieval_agent.py, app/agents/write_dockerfile_agent/write_dockerfile_agent.py]
---
A multi-agent pipeline that synthesises executable SWE-bench-style training environments (Dockerfile plus eval script) from GitHub PRs, with a test-log-analysis agent that verifies each environment and routes repair guidance back to specialist agents; the README reports the resulting dataset and SFT results.

## Items

### 1. technique: A test-analysis agent emits per-agent guidance fields in JSON; the manager re-opens only the agents that received guidance and prepends who found the problem, so repair loops target the faulty stage.
file: `app/agents/test_analysis_agent/test_analysis_utils.py`
> 3. Based on your analysis, provide **clear guidance** to the appropriate agent:
>    - `write_dockerfile_agent`
>    - `write_eval_script_agent`
>    - `context_retrieval_agent`
>    If you think an agent is innocent, you may remain guidance empty.
file: `app/agents/agents_manager.py`
> guidance_for_write_dockerfile_agent = analysis.get(
>             "guidance_for_write_dockerfile_agent", None
>         )
>         if guidance_for_write_dockerfile_agent:
>             if self.disable_run_test == False:
>                 prefix_prompt = "After setting up dockerfile and running tests, the test log analysis agent find that there is a problem with dockefile. Here is his analysis:\n"
>             else:
>                 prefix_prompt = "After analysis, you need modify the dockerfile. Here is the analysis:\n"
>             self.set_agent_status("write_docker_agent", False)

### 2. technique: Environment validity is checked by exit codes, not by the LLM alone: tests run once with only the test patch (must exit non-zero) and once with the gold fix (must exit 0), via an echoed OPENSWE_EXIT_CODE marker.
file: `app/agents/test_analysis_agent/test_analysis_agent.py`
> match = re.search(r"OPENSWE_EXIT_CODE=(\d+)", output)
file: `app/agents/test_analysis_agent/test_analysis_agent.py`
> without_patch_failed = testonly_code != 0
>         with_patch_succeeded = testwithfix_code == 0
>
>         if without_patch_failed and with_patch_succeeded:
>             return True, "Exitcode validation PASSED!"

### 3. technique: Build and test logs longer than 600 lines are cut to the first and last halves with an omission marker before they enter the analysis agent's context.
file: `app/agents/test_analysis_agent/test_analysis_agent.py`
> MAX_LINE_NUM = 600
file: `app/agents/test_analysis_agent/test_analysis_agent.py`
> head_size = MAX_LINE_NUM // 2
>         tail_size = MAX_LINE_NUM - head_size
>
>         head = lines[:head_size]
>         tail = lines[-tail_size:]
>         omission = f"[..., {len(lines) - head_size - tail_size} lines omitted ...]"

### 4. technique: Patches over 10000 characters are replaced in the shared task context by their list of touched files, and the eval script is shown to the analyser as a skeleton with the test patch omitted.
file: `app/agents/agents_manager.py`
> def get_patch_basic_info(self, patch: str) -> str:
>         if len(patch) < 10000:
>             return "content:\n" + patch
file: `app/agents/test_analysis_agent/test_analysis_agent.py`
> f"The current eval script (omit test patch to decrease length) used to run tests:\n{self.eval_script_skeleton}"

### 5. technique: Cross-task memory: a successful Dockerfile from the closest earlier version of the same repo is retrieved from a shared results file and offered to the writer agent as an optional reference.
file: `app/agents/agents_manager.py`
> candidates = [
>         r for r in sorted_list if version.parse(ver_map[r["version"]]) <= target_parsed
>     ]
file: `app/agents/write_dockerfile_agent/write_dockerfile_agent.py`
> f"I found a Dockerfile from version {reference_version} of this repo that worked well in a similar setup. "
>                 "You might consider it as a reference—if its configuration aligns with your current environment, it could "
>                 "save you some effort. Otherwise, feel free to adapt or disregard as needed:\n\n"

### 6. technique: A context-retrieval sub-agent explores the repo for up to 10 rounds and hands the writer agents only a summary that must preserve original text with per-section source tags.
file: `app/agents/context_retrieval_agent/context_retrieval_agent.py`
> max_context_retrieval_round: int = 10,
file: `app/agents/context_retrieval_agent/context_retrieval_agent.py`
> The summary must strictly preserve the original content and clearly indicate each section’s source using the format: [Section Title from filename]...[/Section Title from filename].

### 7. instance: The analyser prompt lets the agent declare a task unsolvable to stop spending, and marks the retrieval sub-agent as expensive to call only with precise targets (unmeasured).
file: `app/agents/test_analysis_agent/test_analysis_utils.py`
> - If you think the issue is unsolvable, you may simply set is_finish to true, sparing effort; for example:
>   1. Golden patch does not solve any unittest.
file: `app/agents/test_analysis_agent/test_analysis_utils.py`
> - Calling context_retrieval_agent is expensive. Only suggest using it when there is clearly missing information that is necessary to fix the Dockerfile or evaluation script.

### 8. finding: Training on OpenSWE environments beat SWE-rebench on SWE-bench Verified Pass@1 at both sizes and scaffolds: 62.4% vs 50.2% (SWE-Agent 32B), 66.0% vs 63.4% (72B); combining both gave 68.0% at 72B.
file: `README.md`
> | Training Data         | SWE-Agent 32B | SWE-Agent 72B | CodeAct 32B | CodeAct 72B |
> | :-------------------- | :-----------: | :-----------: | :---------: | :---------: |
> | SWE-rebench           |     50.2%     |     63.4%     |    51.4%    |    62.4%    |
> | **OpenSWE**           |   **62.4%**   |   **66.0%**   |  **59.8%**  |  **65.0%**  |
> | SWE-rebench + OpenSWE |     61.4%     |     68.0%     |    60.3%    |    65.5%    |
file: `README.md`
> With \$891K spent on environment construction and an additional \$576K on trajectory sampling and difficulty-aware curation, the project yields about **13,000 curated trajectories** from roughly **9,000 quality-guaranteed environments**.
limits: Qwen2.5-32B/72B-Base backbones, SFT only; Pass@1 on SWE-bench Verified; number of runs or seeds not stated; scaling curves deferred to the paper.
