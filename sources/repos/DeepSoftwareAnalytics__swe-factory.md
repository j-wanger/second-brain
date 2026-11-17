---
repo: DeepSoftwareAnalytics__swe-factory
url: https://github.com/DeepSoftwareAnalytics/swe-factory
commit: 760b1758c04ba61885972fe8f635c9db3b2c3232
studied: 2026-11-16
files_read: [README.md, app/agents/agents_manager.py, app/agents/test_analysis_agent/test_analysis_agent.py, app/agents/test_analysis_agent/test_analysis_utils.py, app/agents/write_dockerfile_agent/write_dockerfile_agent.py, app/agents/write_eval_script_agent/write_eval_script_utils.py, scripts/judge_fail2pass.py]
---
A pipeline that builds SWE-bench-style issue-resolution benchmarks and training environments: it collects GitHub issues, uses a multi-agent LLM system (SWE-Builder) to write a Dockerfile and test script per task, and validates tasks by fail-to-pass test exit codes.

## Items

### 1. finding: SWE-Builder environment construction on 671 tasks: GPT-4.1-mini 50.2% F2P (337/671) at $0.047 and 26.3 min per task; DeepSeek-v3-0324 42.0%; Kimi-K2 47.8%.
file: `README.md`
> | Base Model                | F2P Rate (%) | Output Rate (%) | Cost (USD) | Time (min) |
> |---------------------------|----------------|------------------|------------|------------|
> | GPT-4.1-mini              | 50.2 (337/671) | 64.8 (435/671)   | 0.047      | 26.3       |
> | DeepSeek-v3-0324          | 42.0 (282/671) | 53.4 (358/671)   | 0.037      | 23.0       |
> | Kimi-K2  | 47.8 (321/671) | 63.2 (424/671)   | 0.056      | 30.2       |
limits: three base models, 671 task instances; trials, seeds and whether cost/time are per task are not stated in the README; the README run example uses temperature 0.2 and 10 conversation rounds.

### 2. finding: Fine-tuning on trajectories from 2,809 Python task instances built with the pipeline raised Qwen2.5-Coder-14B-instruct resolve rate from 5.8% to 21.0%.
file: `README.md`
> * **[Sep. 17, 2025]**: *Build your own SWE-GYM with SWE-Factory!* We trained a series of LLMs on 2,809 Python task instances constructed with our framework, all demonstrating effective performance improvements. For instance, the resolve rate of the fine-tuned Qwen2.5-Coder-14B-instruct model increased from 5.8% to 21.0%. The training trajectories sampled from our 2,809 task instances and fine-tuned models are open-sourced on <a href="https://huggingface.co/SWE-Factory">🤗 Huggingface</a>.
limits: evaluation benchmark and number of runs not stated in the README; one model given as example.

### 3. technique: A test-analysis agent reads the run log and returns JSON with is_finish plus per-agent guidance fields; the manager re-opens only the agents that got guidance (Dockerfile writer, eval-script writer, context retriever) and injects the guidance as a user message, up to a max iteration count.
file: `app/agents/test_analysis_agent/test_analysis_utils.py`
> "is_finish": true/false,  # Set to true only if all tests have passed successfully. If the target tests were not executed, set to false.
> "guidance_for_write_dockerfile_agent": "<Provide detailed guidance if modifications are needed>",
> "guidance_for_write_eval_script_agent": "<Provide detailed guidance if modifications are needed>",
> "guidance_for_context_retrieval_agent": "<Specify what additional information from the target repository is needed, if any>",
file: `app/agents/agents_manager.py`
> guidance_for_write_dockerfile_agent = analysis.get("guidance_for_write_dockerfile_agent", None)
> if guidance_for_write_dockerfile_agent:
file: `app/agents/agents_manager.py`
> self.set_agent_status("write_docker_agent",False)
> self.agents_dict['write_docker_agent'].add_user_message(f'{prefix_prompt}{guidance_for_write_dockerfile_agent}\n\n')

### 4. technique: Environment memory pool: successful setups are appended to a shared results file, and a new task for the same repo gets the Dockerfile of an exact or closest earlier version offered as an optional reference in its prompt.
file: `app/agents/agents_manager.py`
> exact_matches = [r for r in same_repo if r['version'] == target_version]
> if exact_matches:
>     return random.choice(exact_matches)
> candidates = [r for r in sorted_list if version.parse(ver_map[r['version']]) <= target_parsed]
file: `app/agents/write_dockerfile_agent/write_dockerfile_agent.py`
> f"I found a Dockerfile from version {reference_version} of this repo that worked well in a similar setup. "
> "You might consider it as a reference—if its configuration aligns with your current environment, it could "
> "save you some effort. Otherwise, feel free to adapt or disregard as needed:\n\n"

### 5. technique: Test logs over 600 lines are cut to the first and last halves of a 600-line budget (numbered) with an omission marker before the analysis agent sees them; the eval script is shown as a skeleton without the test patch to save length.
file: `app/agents/test_analysis_agent/test_analysis_agent.py`
> MAX_LINE_NUM = 600
file: `app/agents/test_analysis_agent/test_analysis_agent.py`
> head_size = MAX_LINE_NUM // 2
> tail_size = MAX_LINE_NUM - head_size
file: `app/agents/test_analysis_agent/test_analysis_agent.py`
> self.add_user_message(f'The current eval script (omit test patch to decrease length) used to run tests:\n{self.eval_script_skeleton}')

### 6. technique: Agent-written test scripts must echo a fixed exit-code marker; task validity is then judged without an LLM by comparing the exit code before and after the gold patch (fail before, pass after = fail2pass).
file: `app/agents/write_eval_script_agent/write_eval_script_utils.py`
> 6. You MUST capture the exit code immediately after running the tests using ``rc=$? '', and then echo: ``OMNIGRIL_EXIT_CODE=$rc''. This ensures the judge can determine whether the tests passed successfully.
file: `scripts/judge_fail2pass.py`
> prev_fail = (prev_exit != 0)
> after_pass = (after_exit == 0)
>
> if prev_fail and after_pass:
>     return "fail2pass"
file: `README.md`
> **Note:** Although our automated validation demonstrates high precision, manual checks are recommended to ensure dataset quality, particularly to identify and filter out error-to-pass cases.
