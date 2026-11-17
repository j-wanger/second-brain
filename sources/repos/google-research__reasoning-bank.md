---
repo: google-research__reasoning-bank
url: https://github.com/google-research/reasoning-bank
commit: ed80611788292ea739f1effd31f16c53823b8a0d
studied: 2026-11-16
files_read: [README.md, WebArena/prompts/memory_instruction.py, WebArena/memory_management.py, WebArena/induce_memory.py, WebArena/induce_scaling.py, WebArena/pipeline_memory.py, WebArena/pipeline_scaling.py, WebArena/run.py, WebArena/agents/legacy/agent.py, WebArena/prompts/autoeval_prompts.py, WebArena/reeval_memevol_prompt.py, WebArena/webarena_patch.py, SWE-Bench/run.sh, third_party/src/minisweagent/memory/instruction.py, third_party/src/minisweagent/agents/default.py, third_party/src/minisweagent/run/extra/swebench.py]
---
Research code for ReasoningBank, an agent memory that distills reusable reasoning strategies from both successful and failed trajectories, retrieves them by query similarity for new tasks, and combines memory with parallel test-time scaling, on WebArena and SWE-Bench. The repo reports no numbers; results are in the paper only.

## Items

### 1. technique: After each task, an LLM judge labels the trajectory success or fail, and a matching prompt distills at most 3 titled memory items; failures yield preventive lessons instead of being discarded
file: `WebArena/induce_memory.py`
>     if args.memory_mode == "reasoningbank":
>         if autoeval_thoughts:
>             status_label = "succeeded" if ex['status'] == 'success' else "failed"
>             trajectory += f"\n\nThe task {status_label} because: {autoeval_thoughts}"
>         if ex['status'] == 'success':
>             generated_memory_item, _ = llm_client.one_step_chat(trajectory, system_msg=SUCCESSFUL_SI, temperature=1.0)
>         else:
>             generated_memory_item, _ = llm_client.one_step_chat(trajectory, system_msg=FAILED_SI, temperature=1.0)
file: `WebArena/prompts/memory_instruction.py`
>   - You must first reflect and think why the trajectory failed, and then summarize what lessons you have learned or strategies to prevent the failure in the future.
>   - You can extract *at most 3* memory items from the trajectory.
>   - You must not repeat similar or overlapping items.
>   - Prefer concrete, actionable recovery procedures over abstract principles. Do not embed specific product names, queries, or literal string contents from the task.

### 2. technique: Memory items use a fixed title / when-to-use description / 1-3 sentence content schema, and the judge's stated reason for success or failure is appended to the trajectory before distillation
file: `WebArena/prompts/memory_instruction.py`
> # Memory Item i
> ## Title <the title of the memory item>
> ## Description <one sentence summary describing when or when NOT to use the memory item>
> ## Content <1-3 sentences describing the insights learned to successfully accomplishing similar tasks in the future>
file: `WebArena/induce_memory.py`
>     # Load autoeval thoughts if available, and append to trajectory so the
>     # memory LLM knows why the task succeeded or failed.

### 3. technique: Retrieval embeds the new query with an instruction prefix, scores it against cached past-query embeddings, takes the top 1 prior task, and writes its memory items into the system prompt
file: `WebArena/memory_management.py`
>     task = "Given the prior web navigation queries, your task is to analyze a current query's intent and select relevant prior queries that could help resolve it."
> 
>     instruction_query = get_detailed_instruct(task, cur_query)
>     instruct_vec = embed_query_with_gemini(instruction_query, dimensionality=3072)
file: `WebArena/run.py`
>         res = select_memory(n=1,
>                             reasoning_bank=reasoning_bank,
>                             cur_query=cur_query,

### 4. technique: Injected memory comes with an instruction that the agent must explicitly decide, at each step, whether each memory item applies before acting
file: `WebArena/agents/legacy/agent.py`
>                 sys_msg += "\n\n" + "Below are some memory items that I accumulated from past interaction from the environment that may be helpful to solve the task. You can use it when you feel it's relevant. In each step, please first explicitly discuss if you want to use each memory item or not, and then take action."

### 5. technique: Memory-aware test-time scaling runs N parallel trials of one task, then a self-contrast prompt compares successful and failed attempts to extract at most 5 transferable memory items
file: `WebArena/prompts/memory_instruction.py`
> Use **self-contrast reasoning**:
>   - Identify patterns and strategies that consistently led to success.
>   - Identify mistakes or inefficiencies from failed trajectories and formulate preventative strategies.
>   - Prefer strategies that generalize beyond specific pages or exact wording.
> 
> ## Important notes
>   - Think first: Why did some trajectories succeed while others failed?
>   - You can extract *at most 5* memory items from all trajectories combined.
file: `WebArena/pipeline_scaling.py`
>         for i in range(args.num_trials):
file: `WebArena/induce_scaling.py`
>         if reward == 0:
>             status = "success"
>         else:
>             status = "fail"
Note: the scaling inducer labels `reward == 0` as success, the opposite of `induce_memory.py` (`if reward == 1:` -> success); the labels only appear in `get_info`, and the parallel prompt receives raw steps without them, so the effect on the extracted memory is unclear from the code.

### 6. instance: The SWE-Bench variant labels its own trajectories with a single zero-temperature LLM call answering success or fail, with no test execution, before writing memory (unmeasured)
file: `third_party/src/minisweagent/run/extra/swebench.py`
>     prompt = f"Task: {task}\n\nTrajectory:\n{trajectory}\n\nDid the agent successfully complete the task? Answer with 'success' or 'fail' only."
file: `third_party/src/minisweagent/run/extra/swebench.py`
>     if "success" in response:
>         return True
