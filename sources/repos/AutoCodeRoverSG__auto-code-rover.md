---
repo: AutoCodeRoverSG__auto-code-rover
url: https://github.com/AutoCodeRoverSG/auto-code-rover
commit: 585d3e639aeda58ef0b6a151dd1cc2721a94d267
studied: 2026-11-16
files_read: [README.md, EXPERIMENT.md, app/inference.py, app/config.py, app/agents/agent_search.py, app/agents/agent_proxy.py, app/agents/agent_write_patch.py, app/agents/agent_reviewer.py, app/agents/agent_select.py, app/api/review_manage.py, app/search/search_manage.py, app/search/search_backend.py, app/analysis/sbfl.py, results/acr-run-1/new_eval_results/README.md, results/acr-run-2/new_eval_results/README.md, results/acr-run-3/new_eval_results/README.md, results/acr-val-only/new_eval_results/README.md, results/acr-val-sbfl/new_eval_results/README.md, results/acr-run-1/stats.json, results/acr-val-sbfl/stats.json]
---
Research issue-resolution agent (ISSTA 2024) that splits work into an LLM-driven context-retrieval stage over AST-aware code-search APIs and a patch-generation stage, optionally adding a reproducer test, a reviewer agent, regression validation, spectrum-based fault localization and an LLM patch selector.

## Items

### 1. technique: The search agent answers in free text; a separate proxy agent converts it to JSON, which code checks against the real search API signatures and argument counts, retrying up to 5 times before asking the search agent to redo its answer
file: `app/agents/agent_proxy.py`
> def run_with_retries(text: str, retries=5) -> tuple[str | None, list[MessageThread]]:
file: `app/agents/agent_proxy.py`
>             function = getattr(SearchBackend, func_name, None)
>             if function is None:
>                 return False, f"the API call '{api_call}' calls a non-existent function"
file: `app/search/search_manage.py`
>                 search_result_msg = "The search API calls seem not valid. Please check the arguments you give carefully and try again."
>                 generator_input = (search_result_msg, True)

### 2. technique: Code-search tools work on the AST (classes, methods) rather than strings; a class search returns only its signature, and when more than 3 matches exist the result collapses to file names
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

### 3. technique: Retrieval alternates select-tools and analyze-results turns, and ends when the model names bug locations each with an "intended behavior"; the patch agent then gets only those locations instead of the whole search transcript, falling back to the transcript when no location was found
file: `app/agents/agent_search.py`
>     "2. where are bug locations: buggy files, classes, and methods. "
>     "Only include the necessary locations that need to be fixed. "
>     "For each bug location, you should also describe the intended behavior of the code at that location, "
file: `app/agents/agent_write_patch.py`
>         if self.bug_locs:
>             # bug location is available
>             thread = MessageThread()
>             thread.add_system(SYSTEM_PROMPT)
>             thread.add_user(f"Here is the issue:\n{self.issue_stmt}")
>             thread.add_user(self._construct_code_context_prompt())
>         else:
>             # bug location not there; we use the search conv history to at least get some context
file: `app/config.py`
> conv_round_limit: int = 15

### 4. technique: Edits are written as original/patched snippet pairs that must match the file exactly; code converts them to a diff and the patch agent retries up to 3 times until the patch applies
file: `app/agents/agent_write_patch.py`
> This original code snippet MUST match exactly to a continuous block of code in the original program,
> since the system will use this to locate the code to be modified.
file: `app/agents/agent_write_patch.py`
>         raise InvalidLLMResponse(
>             f"Failed to write an applicable patch in {retries} attempts"
>         )

### 5. technique: A reviewer agent sees the issue, a reproducer test, its output before and after the patch, and is told both test and patch may be wrong; it returns separate yes/no verdicts and advice for each
file: `app/agents/agent_reviewer.py`
>     "Engineer A has written a reproduction test for the issue. "
>     "Engineer B has written a patch for the issue. "
>     "Your task is to decide whether the created patch resolves the issue."
>     "NOTE: both the test and the patch may be wrong."
file: `app/agents/agent_reviewer.py`
>             "patch-correct": self.patch_decision.value,
>             "patch-analysis": self.patch_analysis,
>             "patch-advice": self.patch_advice,
>             "test-correct": self.test_decision.value,

### 6. technique: Final patch choice is a cascade: a reviewer-approved patch wins; else patches passing regression tests go to an LLM selector that first analyzes root cause; the whole pipeline reruns up to 3 times, cycling through the given models
file: `app/inference.py`
>             selected_patch = p
>             reason = "reviewer-approved"
file: `app/inference.py`
>                     reason = "agent-selected,multiple-pass-regression"
file: `app/agents/agent_select.py`
>     prefix_thread.add_user("First, please analyze the root cause of the issue.")
file: `app/config.py`
> overall_retry_limit: int = 3

### 7. technique: Results of external analysis (spectrum-based fault localization, a reproducer's output) are added to the search context as optional hints the model may ignore
file: `app/agents/agent_search.py`
>         sbfl_prompt = "An external analysis tool has been deployed to identify the suspicious code to be fixed. You can choose to use the results from this tool, if you think they are useful."

### 8. finding: On SWE-bench-lite with gpt-4-0125-preview, three plain runs resolved 54, 57 and 57 tasks; adding validation resolved 55, and validation plus SBFL resolved 66 (300 tasks per run)
file: `results/acr-run-1/new_eval_results/README.md`
> | Yes | 54 | 21.69% |
file: `results/acr-run-2/new_eval_results/README.md`
> | Yes | 57 | 23.95% |
file: `results/acr-run-3/new_eval_results/README.md`
> | Yes | 57 | 23.55% |
file: `results/acr-val-only/new_eval_results/README.md`
> | Yes | 55 | 21.65% |
file: `results/acr-val-sbfl/new_eval_results/README.md`
> | Yes | 66 | 25.0% |
file: `results/acr-run-1/stats.json`
>     "num_tasks": 300,
>     "model": "gpt-4-0125-preview",
file: `results/acr-run-1/stats.json`
>     "total_cost": 127.79148000000008,
limits: one run per configuration except plain (3 runs); the result tables count 238 to 264 evaluated instances, not 300, so the percentages use a smaller denominator; single model gpt-4-0125-preview; no statement on whether the SBFL gain exceeds run-to-run variance.

### 9. finding: Later version v20240620 reports 30.67% pass@1 on SWE-bench lite at under $0.7 and within 7 minutes per task, and 46.20% on SWE-bench Verified
file: `README.md`
> [Update on June 20, 2024] AutoCodeRover(v20240620) now resolves **30.67%** of issues (pass@1) in SWE-bench lite! AutoCodeRover achieved this efficacy while being economical - each task costs **less than $0.7** and is completed within **7 mins**!
file: `README.md`
> - [November 21, 2024] AutoCodeRover(v20240620) achieves **46.20%** efficacy on SWE-bench Verified and **24.89%** on full SWE-bench.
limits: README claims; model and run count not stated there; the public repo is noted as not the latest version.
