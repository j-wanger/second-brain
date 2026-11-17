---
repo: meituan-longcat__vitabench-2.0
url: https://github.com/meituan-longcat/vitabench-2.0
commit: f60169e89f30499cb7883f3dad76bd03facc908d
studied: 2026-11-16
files_read: [README.md, src/vita/memory.yaml, src/vita/memory/base.py, src/vita/memory/rewrite_memory.py, src/vita/memory/full_context.py, src/vita/memory/rag_memory.py, src/vita/prompts/memory_update_prompt.yaml, src/vita/prompts/personalization_agent_addendum.yaml, src/vita/orchestrator/personalization_orchestrator.py, src/vita/agent/personalization_agent.py]
---
Benchmark and harness for long-term personalization of tool-using agents: each of 56 simulated users runs a sequence of service subtasks (delivery, in-store, travel), memory is updated between subtasks by a pluggable backend, and the agent is scored per subtask against a rubric by an LLM judge.

## Items

### 1. finding: Even with the full interaction history in context, the best model reached Avg@4 0.503 and Pass^4 0.337 on long-term personalization; top models scored lower under agentic memory (0.454) and RAG memory (0.430).
file: `README.md`
> Our results show that even SOTA models reach only **~50% Avg@4** under Full Context and degrade further under realistic memory settings, indicating that long-horizon personalization and proactivity remain open challenges for current LLM agents.
file: `README.md`
>     <tr><td><strong>Claude-Opus-4.6</strong></td><td align="center"><strong>0.503</strong></td><td align="center">0.664</td><td align="center"><strong>0.337</strong></td><td align="center"><strong>0.454</strong></td><td align="center">0.645</td><td align="center"><strong>0.259</strong></td><td align="center">0.430</td><td align="center">0.566</td><td align="center"><strong>0.299</strong></td></tr>
file: `README.md`
> | Users (tasks)           |    56    |
> | Subtasks (total)        |   771    |
limits: 56 users / 771 subtasks; 4 rollouts per task; Chinese-language tasks (English version "coming soon"); LLM-judged rubric scores; Full Context is head-truncated at a 102400-token default, so it is not literally the full history for long users.

### 2. finding: For weaker models a consolidated (rewritten) memory beat raw full context: GPT-3.5-Turbo Avg@4 0.231 vs 0.140 and GPT-4o-mini 0.084 vs 0.067, while the strongest models did best with full context.
file: `README.md`
>     <tr><td>GPT-4o-mini</td><td align="center">0.067</td><td align="center">0.180</td><td align="center">0.006</td><td align="center">0.084</td><td align="center">0.229</td><td align="center">0.008</td><td align="center">0.094</td><td align="center">0.227</td><td align="center">0.011</td></tr>
>     <tr><td>GPT-3.5-Turbo</td><td align="center">0.140</td><td align="center">0.314</td><td align="center">0.019</td><td align="center">0.231</td><td align="center">0.467</td><td align="center">0.056</td><td align="center">0.205</td><td align="center">0.409</td><td align="center">0.059</td></tr>
limits: column order is Full Context, Agentic Memory, RAG Memory, each Avg@4 / Pass@4 / Pass^4; same 56-user set, 4 rollouts; no significance test reported; who writes the rewritten memory (agent LLM or another) is set at run time.

### 3. technique: A memory backend is a class with read(query) and update(interactions): update runs between subtasks, read(query=subtask instruction) is injected into the system prompt, and any @is_tool methods on the backend are auto-added to the agent's tool list.
file: `src/vita/memory/base.py`
> custom tools via @is_tool decorators. The framework handles the rest:
> - read() output is injected into the agent's system prompt
> - update() is called between subtasks by the orchestrator
> - @is_tool methods are auto-registered into the agent's tool list
file: `src/vita/orchestrator/personalization_orchestrator.py`
>             memory_read_content = self.agent.memory.read(query=subtask.instruction)
file: `src/vita/memory/rag_memory.py`
>     @is_tool(ToolType.READ)
>     def query_preference_memory(self, query: str) -> str:

### 4. technique: Rewrite memory has an LLM merge current memory with new interactions (retain still-valid, update contradicted, add new), tells the model its token budget in the prompt to avoid silent truncation, and falls back to appending raw interactions on an empty response or error.
file: `src/vita/prompts/memory_update_prompt.yaml`
>   1. **Retain** valid preference information from existing memory
>   2. **Update** old preferences that contradict new interactions
>   3. **Add** new preferences discovered from new interactions
file: `src/vita/memory/rewrite_memory.py`
>         # Tell the model its output budget. Without this, the model has no
>         # idea how long a summary is acceptable, and generate(max_tokens=...)
>         # silently truncates anything that runs past it. Matches the hard cap
>         # passed to the gateway below.
file: `src/vita/memory/rewrite_memory.py`
>             logger.error(f"Error during LLM memory update: {e}. Falling back to append.")

### 5. technique: Full-context memory keeps the most recent 102400 tokens by cutting from the head and dropping the partial first line; RAG memory splits each interaction into 512-token chunks and returns the top 8 above cosine 0.3.
file: `src/vita/memory.yaml`
>   - name: full_context
>     max_tokens: 102400
file: `src/vita/memory/full_context.py`
>     count exceeds max_tokens, the oldest content (head) is removed so only
>     the most recent max_tokens tokens are returned. Truncation happens at a
>     token boundary; the first (possibly partial) line after truncation is
>     dropped so the returned text starts at a line boundary.
file: `src/vita/memory.yaml`
>   - name: rag
>     top_k: 8
>     similarity_threshold: 0.3
>     chunk_size: 512
>     chunk_overlap: 0

### 6. technique: Memory comparisons are bracketed by a no-memory baseline and an oracle that injects the ground-truth preference text, with every other setting (steps, concurrency, agent/user/judge LLMs) held identical across backends.
file: `README.md`
> | `null` | No memory (baseline lower bound) |
> | `groundtruth` | Injects the canonical preference memory directly (oracle upper bound) |
file: `README.md`
> `scripts/run_memory_benchmark.sh` launches one `vita run` per memory type concurrently, holding `--max-steps`, `--max-concurrency` and the agent/user/evaluator LLMs identical across runs (the only fair way to compare backends):

### 7. technique: When outcome reward is enabled, a subtask that made a write action scores min(trajectory reward, action reward), so a good conversation cannot hide a wrong final action.
file: `src/vita/orchestrator/personalization_orchestrator.py`
>         If the subtask contains no WRITE tool calls, outcome is marked N/A and the
>         trajectory reward is returned unchanged. Otherwise the judge LLM scores the
>         last resolved action against the rubric and the subtask reward becomes
>         min(traj_reward, action_reward).

### 8. instance: The agent prompt tells it to rank preference match above ratings and distance and not to re-ask what memory already answers (unmeasured).
file: `src/vita/prompts/personalization_agent_addendum.yaml`
>   - Prioritize completing tasks based on preference memory; preference match takes precedence over store ratings, distance, and other factors
file: `src/vita/prompts/personalization_agent_addendum.yaml`
>   - Confirm recommendations based on preferences with the user, but don't excessively question things that are already answered in memory
