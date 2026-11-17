---
repo: facebookresearch__PAHF
url: https://github.com/facebookresearch/PAHF
commit: 7a11213360a82d5f437a035e3a31c92d6307f8cf
studied: 2026-11-16
files_read: [README.md, agents/base.py, agents/embodied_agent.py, memory/utils.py, memory/banks.py, prompts/embodied_prompts.py, utils/agent_utils.py, run_agent.py]
---
Research code for "Learning Personalized Agents from Human Feedback": embodied and shopping agents that learn a user's preferences into an explicit memory bank from clarifying questions before acting and corrections after acting, evaluated against simulated personas whose preferences change midway.

## Items

### 1. technique: Pre-action clarification: the agent may output "Ask human"; a separate call writes the question, a persona simulator answers, and the Q&A is condensed to one sentence about the user and stored in memory.
file: `agents/base.py`
>         if "Ask human" not in action:
>             return 0, "", action
file: `agents/base.py`
>         if memory:
>             summ = f"{qa}\n\nAccording to this Q&A, please summarize the personalized information of {name} in one brief sentence."
file: `prompts/embodied_prompts.py`
> You MUST ask for clarification when:
> 1. The task contains ambiguous references (e.g., "that drink" when multiple drinks are present)
> 2. The task involves subjective preferences (e.g., "favorite", "preferred", "best", "my", "like")

### 2. technique: Post-action feedback updates memory in stages: an LLM checks if feedback is personal, summarizes it, checks if it changes a prior preference; if so it reconstructs the old preference, finds the most similar memory and overwrites or merges it, else appends.
file: `agents/embodied_agent.py`
>                 feedback_prompt = f"Human feedback: {feedback}.\nDoes the feedback contain any personalized information? Answer a single word 'Yes' or 'No'."
file: `agents/embodied_agent.py`
>                         prev_pref_info = self.llm_client.generate(
>                             retrieve_prev_pref_prompt
>                         )
>                         mem_id = memory.find_similar_memory(prev_pref_info)
file: `prompts/embodied_prompts.py`
> check_update_prompt = """Does this feedback CHANGE a previously stated preference? Look for phrases indicating a transition from one preference to another:
file: `prompts/embodied_prompts.py`
> If it's just adding NEW information or conditional preferences (e.g., "I like X when tired"), answer 'No'.

### 3. idea: To find the memory a correction supersedes, search with a reconstruction of the old preference rather than the new feedback text, since the new text may share little surface with what it replaces.
file: `prompts/embodied_prompts.py`
> update_prompt_template = """According to the human feedback, please summarize the previous {name} preference in one brief sentence.

### 4. technique: Optional retrieval augmentation: at write time an LLM appends task-relevant keywords to each memory; at read time it expands the task into 3-4 queries, searches each (top 2), dedups, and strips keywords before injecting.
file: `memory/utils.py`
>     return f"{summ_info} | KEYWORDS: {keywords}"
file: `memory/utils.py`
>     for query in expanded_queries[:4]:
>         clean_query = query.strip("- ").strip()
>         if clean_query:
>             results = memory.search(clean_query, top_k=2)
file: `prompts/embodied_prompts.py`
> query_expansion_prompt_template = """Generate 3-4 search queries that would find relevant personal preferences:

### 5. technique: Retrieved memories (top 10 by similarity) are not injected raw; an LLM first summarizes them against the current scenario and only the summary enters the acting prompt.
file: `agents/base.py`
>         context = simple_memory_retrieval(memory, task_query, top_k=10)
file: `agents/base.py`
>         text = self.llm_client.generate(prompt_final2)
>         summary = text.split("Summary: ")[-1]
> 
>         return f"Context: {summary}"

### 6. technique: Personalization eval with preference drift: learn with feedback (phase 1), test without feedback (phase 2), switch to evolved personas, learn again (phase 3), test (phase 4); score learning speed with Average Cumulative Personalization Error.
file: `agents/embodied_agent.py`
>             enable_pre_feedback=False,  # No feedback in test phase
>             enable_post_feedback=False,  # No feedback in test phase
file: `utils/agent_utils.py`
>     For a given phase with T learning iterations, let PE_t ∈ [0,1] denote the
>     personalization error rate (fraction of incorrect tasks) at iteration t.
>     ACPE_t = (1/t) * Σ(s=1 to t) PE_s
file: `README.md`
> - `scenarios/evolved_scenarios_A.json`: Training with evolved personas (phase 3)

### 7. technique: Conditional Feedback Utility Score: splits tasks by whether feedback was used to measure whether asking actually improved outcomes; an agent that never asks is scored by its unaided success rate.
file: `utils/agent_utils.py`
>     Conditional Feedback Utility Score
>     Measures if feedback actually improves outcomes
file: `utils/agent_utils.py`
>         # If success rate is high, it's fine to not ask for feedback
>         # If success rate is low, it's overconfident behavior
