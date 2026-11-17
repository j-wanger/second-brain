---
repo: zjunlp__MemP
url: https://github.com/zjunlp/MemP
commit: 3066a1b280a39c7433ae37d9a745861903a5d3c4
studied: 2026-11-16
files_read: [README.md, ProcedureMem/memory.py, ProcedureMem/memory_adjust.py, ProcedureMem/memory_utils.py, ProcedureMem/prompt_generator.py, ProcedureMem/run_memp_online.py, ProcedureMem/Alfworld/prompts.py]
---
MemP is the research code for "Memp: Exploring Agent Procedural Memory": it distills past agent trajectories (TravelPlanner, ALFWorld) into reusable workflows, retrieves them for new tasks, and updates, corrects or deletes them as new runs succeed or fail. The repo ships code only; the paper's numbers are not in it.

## Items

### 1. technique: Two ways to build procedural memory from a trajectory: "direct" asks the LLM for one workflow paragraph; "round" first converts each step into a pre_state/action/new_state event, then has the LLM select the critical step IDs.
file: `ProcedureMem/memory.py`
>        if self.build_policy == "round":
>             events = get_llm_response(generate_events_from_trajectory_prompt(query, trajectory), is_string=False)
>             workflow_ids = get_llm_response(generate_workflow_from_events_prompt(query, events), is_string=False)
>             workflow = [events[wid - 1]['action'] for wid in workflow_ids]
>         elif self.build_policy == "direct":
>             workflow = get_llm_response(generate_workflow_from_trajectory_prompt(query, trajectory), is_string=True)
file: `ProcedureMem/prompt_generator.py`
> Your task is to identify the critical events that have a significant impact on fulfilling the query.

### 2. technique: Usage-based deprecation of memory entries: each retrieved workflow counts hits and successes, and any entry with at least 3 hits and a success rate under 0.5 is deleted.
file: `ProcedureMem/memory.py`
>                 if doc.metadata.get("query") == memory:
>                     doc.metadata["hit"] += 1
>                     if reward_list[memory_list.index(memory)]:
>                         doc.metadata["success"] += 1
>                     break
>         del_index = []
>         for doc in self.documents:
>             if doc.metadata.get("hit") >=3 and doc.metadata.get("success")/doc.metadata.get("hit") < 0.5:

### 3. technique: Three memory update policies after each batch: "vanilla" adds every new trajectory, "validation" adds only reward-positive ones, "reflect" adds successes and has an LLM analyze each failure and rewrite the workflow that guided it.
file: `ProcedureMem/memory.py`
>         elif self.update_policy == "validation":
> 
>             item_list = [{"source": "test", "query": query, "trajectory": trajectory} for query, trajectory, reward in zip(query_list, trajectory_list, reward_list) if reward]
file: `ProcedureMem/memory_adjust.py`
> If the reward is False, which means that the trajectory guided by the workflow did not successfully complete the task, then you need to analyze why the task was not completed successfully based on the trajectory and the workflow.
> After that, refine the workflow to make it more accurate and robust, so that it can better guide the completion of the task.

### 4. technique: Retrieval keys are switchable: embedding similarity on the query (score threshold 0.5), on stringified task facts (0.4), random, or "ave_fact", which averages per-fact cosine similarity over the fact keys the query and stored task share.
file: `ProcedureMem/memory.py`
>         if self.retrieve_policy == "query":
>             return self.vector_store.similarity_search_with_score(key, k=self.retrieve_num, score_threshold=0.5)
> 
>         elif self.retrieve_policy == "facts":
>             key = str(key)
>             return self.vector_store.similarity_search_with_score(key, k=self.retrieve_num, score_threshold=0.4)
file: `ProcedureMem/memory.py`
>                 common_keys = set(query_facts_embeddings) & set(doc_facts_embeddings)
>                 if not common_keys:
>                     continue

### 5. technique: Retrieved workflows enter context as "guidelines" appended to the agent's first observation, tagged with the source task they came from, not placed in the system prompt.
file: `ProcedureMem/run_memp_online.py`
>                 workflow = [{"task_name": w[0].metadata.get("query"), "guidelines": w[0].metadata.get('workflow')} for w in workflow]
file: `ProcedureMem/run_memp_online.py`
>                 ob = ob + f'Here are some guidelines of how to solve the similar task:\n{workflow}\n'

### 6. instance: The README says procedural memory built with a stronger model still helps when moved to a weaker model, and that success rises as the memory is refined; the repo holds no numbers for either (unmeasured).
file: `README.md`
> Empirical evaluation on TravelPlanner and ALFWorld shows that as the memory repository is refined agents achieve steadily higher success rates and greater efficiency on analogous tasks. Moreover procedural memory built from a stronger model retains its value migrating the procedural memory to a weaker model can also yield substantial performance gains.
