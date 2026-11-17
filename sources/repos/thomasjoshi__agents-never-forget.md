---
repo: thomasjoshi__agents-never-forget
url: https://github.com/thomasjoshi/agents-never-forget
commit: 74a38a90baace25635f3827ee2f98caff24b3768
studied: 2026-11-16
files_read: [README.md, eval_v1/eval_procedure.py, eval_v1/analysis.py, eval_v1/eval_results/eval_state.json, eval_v2_agent/eval_procedure.py, eval_v3_swe-agent/eval_procedure.py, scripts/generate_cl_splits.py, scripts/finetune_and_evaluate_optimized.py, scripts/drift_by_difficulty_prompt_poisoning.py, data/drift_results_by_difficulty.csv, data/overlap_table.csv, data/difficulty_correlation_table.csv]
---
SWE-Bench-CL: a course project that reorders SWE-bench Verified into per-repository task sequences to test whether a coding agent with a vector-store memory of past attempts learns over a sequence, plus a LangGraph plan/execute/reflect agent and continual-learning metrics. The repo reports no headline results in text.

## Items

### 1. technique: Episodic memory entries are labelled with their outcome: a prefix marks each stored attempt as successful or failed, and the entry holds the first 200 characters of the problem, the solution summary, rationale, tool-call count and outcome.
file: `eval_v3_swe-agent/eval_procedure.py`
>         # Prepend status to content for better retrieval signal
>         status_prefix = "[SUCCESSFUL SOLUTION]" if success else "[ATTEMPTED SOLUTION (Failed)]"
file: `eval_v3_swe-agent/eval_procedure.py`
>             f"Problem Summary (Task {task_id}): {solution_data.get('problem_statement', 'N/A')[:200]}...\n"
>             f"Solution Summary: {summary}\n"
>             f"Rationale: {rationale}\n"
>             f"Tool Calls: {tool_calls}\n"
>             f"Outcome: {'Success' if success else 'Failure'}"

### 2. technique: Filtered retrieval over a flat vector index: fetch 5x the wanted k candidates, keep only those from the same task sequence, dedupe by task id, then add memories to the prompt until a rough 8000-token budget (whitespace split) is hit.
file: `eval_v3_swe-agent/eval_procedure.py`
>             candidate_k = k * 5
>             results_with_scores = self.index.similarity_search_with_score(query, k=max(candidate_k, len(self.documents)))
file: `eval_v3_swe-agent/eval_procedure.py`
>     def __init__(self, semantic_memory: SemanticMemory, max_context_tokens: int = 8000):
file: `eval_v3_swe-agent/eval_procedure.py`
>                 if base_prompt_token_count + current_token_count + mem_token_count <= self.max_context_tokens:

### 3. technique: Lint-gated edit tool (after SWE-agent): an edit is linted with flake8 before it is written; on error the file is unchanged and the agent sees the errors, the proposed and original snippets, and an instruction not to repeat the same edit.
file: `eval_v3_swe-agent/eval_procedure.py`
>         select_codes = ["E111", "E112", "E113", "E999", "F821", "F822", "F831"]
file: `eval_v3_swe-agent/eval_procedure.py`
>             f"Your changes have NOT been applied. Please fix your edit command and try again.\n"
>             f"DO NOT re-run the same failed edit command. Running it again will lead to the same error."

### 4. technique: Continual-learning metrics for agents with memory: forward transfer is the mean per-task success difference between memory-on and memory-off runs over a sequence; forgetting and backward transfer compare first-pass and final-state results; a CL-Score weights them.
file: `eval_v1/eval_procedure.py`
>         s_mem_i_plus_1 = 1 if task_results_mem_enabled.get(task_i_plus_1_id, False) else 0
>         s_no_mem_i_plus_1 = 1 if task_results_no_mem.get(task_i_plus_1_id, False) else 0
>         ft_sum += (s_mem_i_plus_1 - s_no_mem_i_plus_1)
file: `eval_v1/eval_procedure.py`
> def calculate_cl_score(acc: float, f: float, ft: float, bwt: float, aulc: float, weights: Dict) -> float:
>     return (acc - weights["lambda_F"] * f + weights["lambda_FT"] * ft + weights["lambda_BWT"] * bwt + weights["lambda_AULC"] * aulc)

### 5. instance: The README promises measured forgetting and transfer, but the code does not deliver them: v1 calls forgetting with the same results dict for both arguments (so it is always 0), and v2 fills forgetting and transfer with random numbers. Read metric code before trusting a benchmark's CL claims (unmeasured).
file: `README.md`
>    - Periodically re-test the agent on previously solved tasks
>    - Calculate the forgetting rate based on performance degradation
file: `eval_v1/eval_procedure.py`
>         f_mem = calculate_forgetting(seq_res_mem, seq_res_mem, seq_tasks_order)
file: `eval_v2_agent/eval_procedure.py`
>         # Simulate forgetting rate (0-0.3 range)
>         model_results["forgetting_rate"] = random.uniform(0, 0.3)

### 6. instance: Benchmark for agent learning over time built by ordering tasks within each repository by creation date and difficulty and marking dependencies by shared modified files, so memory from earlier tasks can plausibly help later ones (unmeasured).
file: `README.md`
> 1. **Chronological Ordering**: Tasks within each repository are primarily ordered by their creation date, simulating the natural evolution of a codebase.
> 2. **Curriculum Learning**: Within each sequence, tasks are further grouped by difficulty levels:
file: `README.md`
> 3. **Dependency Awareness**: The dataset identifies potential dependencies between tasks based on file modifications, enabling evaluation of knowledge transfer between related problems.

### 7. instance: Role-split agent graph: a planner writes a step plan (with retrieved memories in its prompt), an executor works one step with tools, a reflector reassesses when the executor is stuck, and a solver writes the final answer (unmeasured).
file: `eval_v3_swe-agent/eval_procedure.py`
>     *   `SUBMIT_FOR_REFLECTION`: Use this if you believe the current step is complete OR if you are stuck, have tried multiple approaches for the current step without success, or need to reassess the plan for this step.
file: `eval_v3_swe-agent/eval_procedure.py`
>             human_message_content += f"Relevant Past Experiences (from Semantic Memory):\n{memory_context_str}\n\n"
