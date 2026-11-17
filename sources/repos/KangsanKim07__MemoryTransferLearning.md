---
repo: KangsanKim07__MemoryTransferLearning
url: https://github.com/KangsanKim07/MemoryTransferLearning
commit: 61c6e4e33975cf4720ee7568c7448eb8faca98ff
studied: 2026-11-16
files_read: [README.md, harbor/experiments/prompts/memory.py, harbor/experiments/prompts/llm_judge.py, harbor/experiments/utils/memory_extract.py, mini-swe-agent/src/minisweagent/agents/utils.py, mini-swe-agent/src/minisweagent/agents/default.py]
---
Research code for a paper on cross-domain memory transfer for coding agents: memories (trajectory, workflow, summary, insight) are extracted from runs on several benchmarks, pooled across domains, retrieved by embedding, and injected into a mini-swe-agent system prompt. The README says the main code is "Coming Soon"; the repo holds the extraction prompts and retrieval code inside vendored Harbor and mini-swe-agent.

## Items

### 1. finding: With GPT-5-mini, a cross-domain insight memory pool raised average Pass@3 over 6 benchmarks from 0.523 (zero-shot) to 0.560 (+3.7%); raw trajectory memory gave only 0.534 and fell on TerminalBench2 (0.270 vs 0.315) and MLGym (0.583 vs 0.667).
file: `README.md`
> | Zero-Shot | 0.910 | 0.470 | 0.730 | 0.315 | 0.111 | 0.667 | 0.523 |
> | MTL (T) | 0.940 | 0.490 | 0.770 | 0.270 | 0.122 | 0.583 | 0.534 |
> | MTL (W) | 0.920 | 0.470 | 0.770 | 0.348 | 0.111 | 0.583 | 0.538 |
> | MTL (S) | 0.930 | 0.460 | 0.760 | 0.371 | 0.133 | 0.667 | 0.546 |
> | **MTL (I)** | **0.930** | **0.470** | **0.770** | **0.360** | **0.189** | **0.750** | **0.560** |
> | Δ | +2.0% | 0.0% | +4.0% | +4.5% | +7.8% | +8.3% | **+3.7%** |
file: `README.md`
> ### Main Results (Pass@3 across 6 Benchmarks)
limits: one model (GPT-5-mini); Pass@3; number of seeds/runs and task counts per benchmark not stated in the repo; target benchmark excluded from its own pool per README.

### 2. finding: Cross-domain insight memory (431 memories) averaged 0.630 on three benchmarks vs AgentKB 0.613 with 5,899 memories and ReasoningBank 0.601 with 97.
file: `README.md`
> MTL outperforms ReasoningBank (+2.9%) and AgentKB (+1.7%) with only **431 memories** — far fewer than AgentKB's 5,899 memories.
file: `README.md`
> | ReasoningBank | 97 | 0.920 | 0.750 | 0.133 | 0.601 |
> | AgentKB | 5,899 | 0.920 | 0.720 | 0.200 | 0.613 |
> | **MTL (Ours)** | **431** | **0.930** | **0.770** | **0.189** | **0.630** |
limits: three benchmarks only (LiveCodeBenchv6, SWEBench-Verified, ReplicationBench); AgentKB beats MTL on ReplicationBench (0.200 vs 0.189); trials not stated.

### 3. idea: Agent memory transfers across domains when stored as abstract, task-agnostic insight; concrete low-level traces anchor the agent on the wrong implementation and cause negative transfer.
file: `README.md`
> Abstraction is the key: high-level insights generalize across domains while low-level traces induce negative transfer.
file: `README.md`
> - **Finding 4**: Negative memory transfer arises from domain-mismatched misleading anchors, false validation signals, and misapplied procedural reuse.

### 4. technique: After each run, an LLM writes one insight (title, one-sentence description, 1-3 sentence content) from the trajectory, with separate success and failure prompts, and is told not to name specific files, queries or strings.
file: `harbor/experiments/prompts/memory.py`
> - You must first reflect and think why the trajectory failed, and then summarize what lessons you have learned or strategies to prevent the failure in the future.
> - You can extract only one memory item from the trajectory.
> - Do not mention specific files, queries, or string contents, but rather focus on the generalizable insights.
file: `harbor/experiments/utils/memory_extract.py`
>     system_prompt = INSIGHT_CORRECT_PROMPT if judgement else INSIGHT_WRONG_PROMPT
file: `harbor/experiments/prompts/memory.py`
>   "content": "1-3 sentences describing the insights learned to successfully accomplishing the task"

### 5. technique: Retrieval embeds an LLM-written 3-4 sentence plan for the task (not the raw task), compares it to embeddings of insight titles, takes the top 3 and appends them to the system prompt, asking the agent to state which memory it uses at each step.
file: `mini-swe-agent/src/minisweagent/agents/utils.py`
>             {"role": "system", "content": "Read and think through the task in detail and write a clear, high-level plan for how you will solve it from start to finish. Your plan should be in 3-4 sentences. Do not solve the task, just write the plan."},
file: `mini-swe-agent/src/minisweagent/agents/utils.py`
>     k = 3
>     top_memories = sorted(scored_memories, key=lambda x: -x[0])[:k]
file: `harbor/experiments/utils/memory_extract.py`
>         input=new_memory["title"], # + " " + new_memory["description"] + " " + new_memory["content"],
file: `mini-swe-agent/src/minisweagent/agents/default.py`
>         memory_prompt = get_insight_memory(benchmark_name, None, task)
>         if memory_prompt != "":
>             system_prompt += str(memory_prompt)

### 6. technique: Without ground-truth labels, a run is marked success or failure for memory writing by a strict LLM judge told to distrust the agent's claims and default to FAIL when in doubt.
file: `harbor/experiments/prompts/llm_judge.py`
> 7. **Default to FAIL When in Doubt**
>
>    * If there is any uncertainty about correctness, completeness, safety, or spec compliance,
>      your output must be **FAIL**.
file: `README.md`
> 1. **Memory Generation** — Run the agent across all benchmarks. Use an LLM judge to assess success/failure, then generate all four memory types from each trajectory.
