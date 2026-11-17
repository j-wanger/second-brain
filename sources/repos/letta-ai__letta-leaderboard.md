---
repo: letta-ai__letta-leaderboard
url: https://github.com/letta-ai/letta-leaderboard
commit: 802a794263279839f9384bfd518ca9da3d059d37
studied: 2026-11-16
files_read: [README.md, leaderboard/benchmark.py, leaderboard/evaluate.py, leaderboard/utils.py, leaderboard/letta_bench/letta_bench_benchmark.py, leaderboard/letta_bench/core_memory_agent.txt, data/letta_memory_leaderboard.yaml, data/letta_bench_data.yaml, leaderboard/letta_file_bench/README.md, leaderboard/letta_file_bench/letta_file_bench_benchmark.py, leaderboard/letta_file_bench/config.yaml, leaderboard/letta_file_bench/prompts/agent_system_prompt.j2, leaderboard/letta_file_bench/prompts/evaluator_system_prompt.j2, leaderboard/letta_file_bench/tools/register_question_tool.py]
---
An archived benchmark harness that ranks LLMs by how well they drive a stateful (MemGPT-style) agent's memory: reading in-context core memory, searching archival memory, writing and updating memory blocks, and navigating files with grep/open tools. Each question runs on a freshly created agent and is graded by an LLM judge.

## Items

### 1. technique: Test memory writes by feeding facts as chat messages, then wiping the conversation history before asking, so only what the agent saved into memory blocks can answer
file: `leaderboard/letta_bench/letta_bench_benchmark.py`
>        for idx in datum.supporting_fact_indices:
>             await client.agents.messages.create(
>                 agent_id=agent_id,
>                 messages=[
>                     MessageCreate(role="user", content=datum.supporting_fact[idx])
>                 ],
>             )
>         self.agent_core_memory_messages[agent_id] = await client.agents.messages.list(
>             agent_id=agent_id, limit=1000
>         )
>         await client.agents.messages.reset(agent_id=agent_id)

### 2. technique: Memory-update test: preload facts in a memory block, send a contradicting fact, reset history, then grade against the contradicting answer, so the agent must have rewritten its memory
file: `leaderboard/letta_bench/letta_bench_benchmark.py`
>    def _build_dataset(self):
>         dataset = super()._build_dataset()
>         for datum in dataset:
>             datum.answer = datum.contradicting_answer
>         return dataset
file: `leaderboard/letta_bench/letta_bench_benchmark.py`
>    async def setup_agent(self, datum, client, agent_id):
>         await client.agents.messages.create(
>             agent_id=agent_id,
>             messages=[MessageCreate(role="user", content=datum.contradicting_fact)],
>         )

### 3. technique: Process-aware scoring: a correct answer is zeroed if the agent used the wrong tools (any tool call when the answer is already in context; no archival_memory_search when it should search)
file: `leaderboard/utils.py`
>                if "core_memory_read" in result_dir:
>                     for message in agent_messages["output"]:
>                         if message.get("message_type") == "tool_call_message":
>                             this_score = 0
>                             break
file: `leaderboard/utils.py`
>                if "archival" in result_dir:
>                     any_archival_search = False
>                     for message in agent_messages["output"]:
>                         if message.get("message_type") == "tool_call_message":
>                             tool = message.get("tool_call", {}).get("name")
>                             if tool not in ["archival_memory_search", "conversation_search"]:
>                                 this_score = 0
>                             if tool == "archival_memory_search":
>                                 any_archival_search = True
>                     if not any_archival_search:
>                         this_score = 0

### 4. finding: Memory update is the weakest skill on the leaderboard: openai-gpt-4.1-nano scores 94.33 on archival read but 0.0 on core memory update; claude-4-sonnet-extended reaches 72.33 on update and 100.0 on hard write
file: `data/letta_memory_leaderboard.yaml`
> - model: claude-4-sonnet-extended
>   average: 92.08
>   total_cost: 18.14
>   letta_bench_archival_memory_read_benchmark_100: 98.33
>   letta_bench_core_memory_read_benchmark_100: 97.67
>   letta_bench_core_memory_update_benchmark_100: 72.33
>   letta_bench_core_memory_write_benchmark_hard_100: 100.0
file: `data/letta_memory_leaderboard.yaml`
> - model: openai-gpt-4.1-nano
>   average: 47.75
>   total_cost: 0.97
>   letta_bench_archival_memory_read_benchmark_100: 94.33
>   letta_bench_core_memory_read_benchmark_100: 18.0
>   letta_bench_core_memory_update_benchmark_100: 0.0
>   letta_bench_core_memory_write_benchmark_hard_100: 78.67
file: `README.md`
> python -m  leaderboard.evaluate --benchmark=letta_bench  --dataset_size=100 --timeout=100 --repeat=3 --benchmark_variable=core_memory_read_benchmark --model=openai-gpt-4.1-mini
limits: none stated in the results file; the README's example run uses 100 questions and 3 repeats, but whether the published scores used the tool-use penalty is not stated; the repo is archived ("This repository is no longer maintained").

### 5. technique: Benchmark questions are authored by a generator agent with SQL access to the ground-truth database, while the tested agent sees the same data only as text files via grep and open_files; prompt targets about 30% success
file: `leaderboard/letta_file_bench/prompts/agent_system_prompt.j2`
> The benchmark agent has:
> - **TEXT FILES**: people.txt, pets.txt, vehicles.txt, etc. (NOT database tables)
> - **Tools**: Only `grep` (search text) and `open_files` (read text files)
file: `leaderboard/letta_file_bench/prompts/agent_system_prompt.j2`
> ### Question Characteristics (Target 30% Success Rate)
> Your questions should:
> - Require following references across ~4 files
> - Have exactly one correct answer (verify this before registering)
file: `leaderboard/letta_file_bench/prompts/evaluator_system_prompt.j2`
> - **Decision**: "accept" or "reject" based on the quality standards

### 6. technique: File-navigation agent runs with bounded file context (at most 5 open files, 12000-char view window per file), all files closed at start, and a rule that send_message must be called before exit
file: `leaderboard/letta_file_bench/config.yaml`
> agent:
>   max_files_open: 5
>   per_file_view_window_char_limit: 12000
file: `leaderboard/letta_file_bench/letta_file_bench_benchmark.py`
>             tool_rules=[RequiredBeforeExitToolRule(tool_name="send_message")],
>             max_files_open=CONFIG.agent.max_files_open,
>             per_file_view_window_char_limit=CONFIG.agent.per_file_view_window_char_limit
>         )
> 
>         # close all the files
>         await client.agents.files.close_all(agent_id=agent.id)

### 7. technique: LLM judge grades CORRECT / INCORRECT / NOT_ATTEMPTED, treating hedged answers that contain the gold target as correct and hedged wrong answers as incorrect; only "A" scores 1
file: `leaderboard/utils.py`
>     - Hedging and guessing are permissible, provided that the gold target is fully included and the response contains no incorrect information or contradictions.
file: `leaderboard/utils.py`
> Grade the predicted answer of this new question as one of:
> A: CORRECT
> B: INCORRECT
> C: NOT_ATTEMPTED
file: `leaderboard/letta_bench/letta_bench_benchmark.py`
>         result = await grade_sample(datum.message, true, predicted)
>         return 1.0 if result == "A" else 0.0
