---
repo: nus-apr__auto-code-rover
url: https://github.com/nus-apr/auto-code-rover
commit: 585d3e639aeda58ef0b6a151dd1cc2721a94d267
studied: 2026-11-16
files_read: [README.md, EXPERIMENT.md, app/agents/agent_search.py, app/agents/agent_proxy.py, app/agents/agent_write_patch.py, app/agents/agent_reviewer.py, app/agents/agent_select.py, app/agents/patch_utils.py, app/api/review_manage.py, app/inference.py, app/config.py, app/search/search_backend.py, conf/vanilla-lite.conf, results/acr-run-1/stats.json, results/acr-run-1/new_eval_results/README.md, results/acr-run-2/new_eval_results/README.md, results/acr-run-3/new_eval_results/README.md, results/acr-val-only/new_eval_results/README.md, results/acr-val-sbfl/new_eval_results/README.md]
---
AutoCodeRover is a research agent that resolves GitHub issues in two stages: an LLM gathers context through structure-aware code search APIs, then writes a patch, optionally checked by a generated reproduction test, a reviewer agent and regression tests.

## Items

### 1. technique: Code search tools return AST-level units (class signatures, not bodies); past 3 hits the tool collapses results to file names only, bounding context per call.
file: `app/search/search_backend.py`
> RESULT_SHOW_LIMIT = 3
file: `app/search/search_backend.py`
>         Only the signature of the class is returned. The class signature
>         includes class name, base classes, and signatures for all of its methods/properties.
file: `app/search/search_backend.py`
>         if len(search_res) > RESULT_SHOW_LIMIT:
>             tool_result += "They appeared in the following files:\n"
>             tool_result += SearchResult.collapse_to_file_level(
>                 search_res, self.project_path
>             )

### 2. technique: The reasoning model answers in free text; a separate proxy call converts it to JSON, which is validated against the real search-API signatures (name, arg count) and retried up to 5 times.
file: `app/agents/agent_proxy.py`
> def run_with_retries(text: str, retries=5) -> tuple[str | None, list[MessageThread]]:
file: `app/agents/agent_proxy.py`
>             function = getattr(SearchBackend, func_name, None)
>             if function is None:
>                 return False, f"the API call '{api_call}' calls a non-existent function"
file: `app/agents/agent_proxy.py`
>             if len(func_args) != len(arg_names):
>                 return False, f"the API call '{api_call}' has wrong number of arguments"

### 3. technique: Context retrieval alternates select-APIs and analyze-results turns, ending when the model names bug locations with intended behavior; a model-specific prompt patch is appended for Ollama/Llama models that over-call search.
file: `app/agents/agent_search.py`
> ANALYZE_PROMPT = (
>     "Let's analyze collected context first.\n"
file: `app/agents/agent_search.py`
>         if isinstance(common.SELECTED_MODEL, ollama.OllamaModel):
>             # llama models tend to always output search APIs and buggy locations.
>             analyze_and_select_prompt += "\n\nNOTE: If you have already identified the bug locations, do not make any search API calls."

### 4. technique: Edits are search/replace blocks whose original snippet must match the file exactly; on apply, two indentation guesses are tried and the first that passes a pylint syntax check is kept, else the patch is rejected and regenerated (3 retries).
file: `app/agents/agent_write_patch.py`
> This original code snippet MUST match exactly to a continuous block of code in the original program,
> since the system will use this to locate the code to be modified.
file: `app/agents/patch_utils.py`
>     if lint_python_content(new_prog_1):
>         new_prog = new_prog_1
>     elif lint_python_content(new_prog_2):
>         new_prog = new_prog_2
>     else:
>         return None
file: `app/agents/agent_write_patch.py`
>     def write_applicable_patch_without_feedback(
>         self, retries: int = 3

### 5. technique: A reviewer agent sees a generated reproduction test's output before and after the patch, judges both patch and test (either may be wrong), and its advice is routed as feedback to the patch or test writer, for up to 5 rounds.
file: `app/agents/agent_reviewer.py`
>     "Your task is to decide whether the created patch resolves the issue."
>     "NOTE: both the test and the patch may be wrong."
file: `app/api/review_manage.py`
>     def generator(
>         self, rounds: int = 5
file: `app/api/review_manage.py`
>             if review.patch_decision == ReviewDecision.NO:
>                 feedback = self.compose_feedback_for_patch_generation(
>                     review, test_content
>                 )
>                 self.patch_agent.add_feedback(patch_handle, feedback)

### 6. technique: Final patch choice is a cascade: keep candidates that add no regression failures, take a reviewer-approved one, else ask an LLM selector 3 times and take the majority, told to prefer the patch with the fewest changes.
file: `app/inference.py`
>     candidate_patches = [p for p in patches if may_pass_regression_tests(task, p)]
file: `app/agents/agent_select.py`
>         "NOTE: the patch should only do what is necessary to address the issue. If multiple"
>         " patches look reasonable, choose the one that makes the least changes."
file: `app/agents/agent_select.py`
>     for _ in range(3):
>         response, *_ = model.call(
>             prefix_thread.to_msg(), response_format="json_object", n=3
>         )

### 7. technique: Whole-pipeline retries (default 3) rotate through a list of models, each retry in its own output directory, so later selection can choose across attempts.
file: `app/config.py`
> overall_retry_limit: int = 3
file: `app/inference.py`
>     model_name_cycle = cycle(model_names)
>
>     for idx in range(config.overall_retry_limit):
>         model_name = next(model_name_cycle)
>         set_model(model_name)

### 8. finding: One SWE-bench-lite run of 300 tasks with gpt-4-0125-preview cost 127.79148000000008 USD total, 0.4259716000000003 USD and 36779.8 tokens per task on average, mostly input (33871.2 vs 2908.7 output).
file: `results/acr-run-1/stats.json`
>     "num_tasks": 300,
>     "model": "gpt-4-0125-preview",
file: `results/acr-run-1/stats.json`
>     "total_cost": 127.79148000000008,
>     "avg_cost": 0.4259716000000003,
>     "avg_tokens": 36779.8,
>     "avg_input_tokens": 33871.2,
>     "avg_output_tokens": 2908.7,
limits: single run; prices fixed at 1e-05 per input and output token in the stats file; earlier agent version (commit a5f016d) than later README claims.

### 9. finding: Three repeated runs of the same configuration resolved 54, 57 and 57 SWE-bench-lite tasks (22.04%, 24.36%, 23.75% of tasks whose patch applied), showing run-to-run variance of a few tasks.
file: `results/acr-run-1/new_eval_results/README.md`
> | Yes | 54 | 22.04% |
file: `results/acr-run-2/new_eval_results/README.md`
> | Yes | 57 | 24.36% |
file: `results/acr-run-3/new_eval_results/README.md`
> | Yes | 57 | 23.75% |
limits: rates use different denominators per run (only instances whose patch applied); configuration of each run not described in these files; 3 runs.

### 10. finding: Adding spectrum-based fault localization output to context raised resolved tasks from 55 (21.65%) to 66 (25.0%) in the "val" configuration.
file: `results/acr-val-only/new_eval_results/README.md`
> | Yes | 55 | 21.65% |
file: `results/acr-val-sbfl/new_eval_results/README.md`
> | Yes | 66 | 25.0% |
file: `app/agents/agent_search.py`
>         sbfl_prompt = "An external analysis tool has been deployed to identify the suspicious code to be fixed. You can choose to use the results from this tool, if you think they are useful."
limits: one run per arm; denominators differ (instances with patch output); setup of the two arms inferred from directory names only; with 3-run variance of about 3 tasks (item 9) the gap is larger than noise but not tested.

### 11. finding: AutoCodeRover v20240620 reports 30.67% pass@1 on SWE-bench lite at under $0.7 and within 7 minutes per task, and 46.20% on SWE-bench Verified.
file: `README.md`
> [Update on June 20, 2024] AutoCodeRover(v20240620) now resolves **30.67%** of issues (pass@1) in SWE-bench lite! AutoCodeRover achieved this efficacy while being economical - each task costs **less than $0.7** and is completed within **7 mins**!
file: `README.md`
> - [November 21, 2024] AutoCodeRover(v20240620) achieves **46.20%** efficacy on SWE-bench Verified and **24.89%** on full SWE-bench.
limits: self-reported in README; model not stated alongside the numbers; README notes this public version may lag results on the website.
