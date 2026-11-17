---
repo: langchain-ai__langmem
url: https://github.com/langchain-ai/langmem
commit: 8620b986af5b0c7593e6b7fbece2998690d22d15
studied: 2026-11-16
files_read: [README.md, docs/docs/concepts/conceptual_guide.md, docs/docs/hot_path_quickstart.md, docs/docs/guides/delayed_processing.md, docs/docs/guides/optimize_memory_prompt.md, src/langmem/knowledge/extraction.py, src/langmem/knowledge/tools.py, src/langmem/utils.py, src/langmem/short_term/summarization.py, src/langmem/reflection.py, src/langmem/prompts/gradient.py, src/langmem/prompts/metaprompt.py, src/langmem/prompts/optimization.py]
---
LangMem is a Python library for agent long-term memory: LLM-driven extraction and consolidation of semantic/episodic memories into a store, agent-callable memory tools, running-summary context compaction, and prompt optimization from trajectories ("procedural memory").

## Items

### 1. technique: Memory consolidation as a tool loop: existing memories are passed in with ids, the LLM inserts/patches/removes via parallel tool calls, gets "Memory X updated" tool results, and stops via a Done tool or max_steps (default 1).
file: `src/langmem/knowledge/extraction.py`
>         max_steps = input.get("max_steps")
>         if max_steps is None:
>             max_steps = 1
file: `src/langmem/knowledge/extraction.py`
> class Done(BaseModel):
>     """Only call this tool once you are done forming & consolidating memories.
>     Before that, continue to refine existing memories by patching and removing them
>     or create new ones."""
file: `src/langmem/knowledge/extraction.py`
> f"{self.instructions}\n\nEnrich, prune, and organize memories based on any new information. "
> f"If an existing memory is incorrect or outdated, update it based on the new information. "
> f"All operations must be done in single parallel multi-tool call."
> f" Avoid duplicate extractions. {session}"
file: `src/langmem/knowledge/extraction.py`
>             if is_done or not ai_msg.tool_calls:
>                 break

### 2. technique: Before consolidating, the store manager retrieves related memories using exponentially growing tail windows of the conversation (window size doubling each step, 1 << i messages) as queries, or LLM-generated "hypothetical memory" queries, merged and cut to query_limit (default 5) by score.
file: `src/langmem/utils.py`
> def get_dialated_windows(messages: list, N: int = 5, delimiter="\n\n"):
>     if not messages:
>         return []
>     M = len(messages)
>     seen = set()
>     result = []
>     for i in range(N):
>         size = min(M, 1 << i)
file: `src/langmem/knowledge/extraction.py`
>             instructions="Queries should be formatted as hypothetical memories that would be relevant to the current conversation.",
file: `src/langmem/knowledge/extraction.py`
>         query_limit: int = 5,

### 3. technique: Optional extra consolidation "phases" rerun a memory manager over the store's retrieved plus newly created memories (without the conversation by default) to deduplicate and enrich before writing back.
file: `src/langmem/knowledge/extraction.py`
>                 "You are a memory manager. Deduplicate, consolidate, and enrich these memories.",
file: `src/langmem/knowledge/extraction.py`
>             phase_messages = (
>                 input["messages"] if phase.get("include_messages", False) else []
>             )

### 4. technique: Running-summary compaction: once message tokens reach max_tokens_before_summary, older messages are folded into an extended running summary (budget max_summary_tokens, default 256), never splitting an AI tool call from its tool results.
file: `src/langmem/short_term/summarization.py`
>             "This is summary of the conversation so far: {existing_summary}\n\n"
>             "Extend this summary by taking into account the new messages above:",
file: `src/langmem/short_term/summarization.py`
>     # If the last message is an AI message with tool calls,
>     # include subsequent corresponding tool messages in the summary as well,
>     # to avoid issues w/ the LLM provider
file: `src/langmem/short_term/summarization.py`
>     max_summary_tokens: int = 256,

### 5. technique: Background memory extraction is debounced per thread: submitting a new reflection job for a thread cancels the pending one and schedules the new one after_seconds later, so memory is formed once the conversation goes quiet.
file: `src/langmem/reflection.py`
>         if thread_id in self._pending_tasks:
>             existing = self._pending_tasks.get(thread_id)
>             if existing:
>                 existing.cancel_event.set()
>                 existing.future.cancel()
file: `docs/docs/guides/delayed_processing.md`
> - Redundant work when messages arrive in quick succession
> - Incomplete context when processing mid-conversation
> - Unnecessary token consumption

### 6. technique: "Gradient" prompt optimization splits diagnosis from editing: one LLM call (with think/critique tools, up to 5 reflection steps) recommends minimal edits only when trajectories show failures; a second applies them.
file: `src/langmem/prompts/gradient.py`
> If the prompt seems to do well, then no further action is needed. We ONLY recommend updates if there is evidence of failures.
> When failures occur, we want to recommend the minimal required changes to fix the problem.
file: `src/langmem/prompts/gradient.py`
> DEFAULT_MAX_REFLECTION_STEPS = 5
file: `docs/docs/guides/optimize_memory_prompt.md`
> You can also use the other algorithm types. The "gradient" optimizer divides work between two LLM calls: one to propose improvements and one to apply them to the actual prompt.

### 7. technique: For multi-prompt (compound) systems, a classifier first attributes degraded trajectories to specific named prompt modules, validated against the allowed names, and only those prompts are optimized, concurrently.
file: `src/langmem/prompts/optimization.py`
>                 """After analyzing the provided trajectories, determine which prompt modules (if any) contributed to degraded performance."""
file: `src/langmem/prompts/optimization.py`
>             updated_results = await asyncio.gather(
>                 *[self._optimizer(trajectories, prompt=p) for p in which_to_update]
>             )

### 8. idea: Memory written in the hot path (agent tool calls) gives immediate updates but adds latency and burdens tool choice; background extraction after the conversation adds no latency and gives higher recall.
file: `docs/docs/concepts/conceptual_guide.md`
> This approach is easy to implement and lets the agent itself choose how to store and update its memory. However, it adds perceptible latency to user interactions, and it adds one more obstacle to the agent's ability to satisfy the user's needs.
file: `docs/docs/concepts/conceptual_guide.md`
> "Subconscious" memory formation refers to the technique of prompting an LLM to reflect on a conversation after it occurs (or after it has been inactive for some period), finding patterns and extracting insights without slowing down the immediate interaction or adding complexity to the agent's tool choice decisions. This approach is perfect for ensuring higher recall of extracted information.

### 9. idea: Collection memories trade precision against recall: over-extraction dilutes search precision, under-extraction loses recall; a single-document profile updated in place avoids accumulating extraneous memories when only current state matters.
file: `docs/docs/concepts/conceptual_guide.md`
> If the system over-extracts, this could lead to reduced precision of memories when your agent needs to search the store. If it under-extracts, this could lead to low recall.
file: `docs/docs/concepts/conceptual_guide.md`
> When new information arrives, it updates the existing document rather than creating a new one. This approach is ideal when you only care about the latest state and want to avoid remembering extraneous information.

### 10. instance: Docs say recall should weigh importance and recency/frequency "strength" alongside similarity, but the store manager code ranks retrieved memories by search score alone (unmeasured).
file: `docs/docs/concepts/conceptual_guide.md`
> Finally, memory relevance is more than just semantic similarity. Recall should combine similarity with "importance" of the memory, as well as the memory's "strength", which is a function of how recently/frequently it was used.
file: `src/langmem/knowledge/extraction.py`
>             key=lambda it: it.score if it.score is not None else float("-inf"),
