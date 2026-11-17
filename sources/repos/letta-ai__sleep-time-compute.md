---
repo: letta-ai__sleep-time-compute
url: https://github.com/letta-ai/sleep-time-compute
commit: ffdf6626178f55318e1109610fecd95f58b9ee28
studied: 2026-11-16
files_read: [README.md, run_stateful_gsm_symbolic.py, run_stateful_aime.py, run_stateful_aime_stream.py, create_stateful_gsm_symbolic.py, evaluate_stateful_aime.py, evaluate_gsm_symbolic.py, prompts/system/sleep_time_base.txt, prompts/system/sleep_time_base_aime.txt, prompts/system/convo_verbosity_0.txt, prompts/system/convo_verbosity_4.txt, prompts/persona/persona_verbosity_0.txt]
---
Paper code for "Sleep-time Compute": a background agent reasons over a context before the user's question arrives and writes its precomputed inferences into a memory block that the answering agent shares, so less compute is spent at query time. The repo holds the experiment scripts and prompts; the paper's measured results are not in the repo.

## Items

### 1. idea: Spend compute offline on the context before a query arrives, store the inferences in memory, and let the query-time agent reuse them instead of reasoning from scratch
file: `prompts/system/sleep_time_base_aime.txt`
> Make as many inferences as possible about the part of the problem you are given so as to help yourself answer the fully problem more quickly once it is given to you later.
file: `prompts/system/convo_verbosity_0.txt`
> You use the information in the `rethink_memory_block` to answer the questions
> rather than thinking on the spot.  Do not recompute anything that already exists in the `rethink_memory_block`.

### 2. technique: A sleep-time agent and a test-time agent share one memory block (5000-char limit); the sleep-time agent's only tools are rethink_memory, which overwrites the block, and finish_rethinking_memory
file: `run_stateful_gsm_symbolic.py`
>            new_memory = client.blocks.create(label="rethink_memory_block", value="[empty]", limit=5000)
file: `run_stateful_gsm_symbolic.py`
>                block_ids=[new_memory.id],
>                 llm_config=sleep_time_llm_config,
>                 embedding="openai/text-embedding-ada-002",
>                 tool_ids=[rethink_tool.id, finish_rethink_tool.id],
>                 include_base_tools=False,
file: `run_stateful_gsm_symbolic.py`
>        agent_state.memory.update_block_value(label=target_block_label, value=new_memory)
file: `prompts/system/sleep_time_base_aime.txt`
> When you call `rethink_memory` it will fully re-write the existing memory block, so if there is existing information in the memory block that useful for answering the question, make sure to copy over that information again when you call `rethink_memory`.

### 3. technique: Build a "stateful" benchmark from a single-turn one by splitting each problem into context (all sentences but the last) and question (the last sentence); context goes to the sleep-time agent first
file: `create_stateful_gsm_symbolic.py`
>            context = ". ".join(sentences[:-1]).strip() + "."
>             question = sentences[-1] + ("." if ends_with_period else "")
file: `run_stateful_gsm_symbolic.py`
>                response = client.agents.messages.create(agent_id=sleep_time_agent.id, messages=[MessageCreate(role="user", content="[trigger_rethink_memory] New situation:" + context)])

### 4. technique: Test-time compute is swept with five verbosity system prompts (0 to 4), from answer-only to re-derive-and-double-check, and the evaluator reports accuracy alongside average test-time and sleep-time completion tokens
file: `prompts/system/convo_verbosity_4.txt`
> If you use any numbers from the `rethink_memory_block`
> you first recompute and double check your answers.
file: `evaluate_stateful_aime.py`
>        "accuracy": sum(grades) / len(grades),
>         "test_time_avg_tokens": sum(chat_tokens) / len(chat_tokens),
>         "sleep_time_avg_tokens": sum(sleep_tokens) / len(sleep_tokens),

### 5. technique: An ablation flag sends the test-time agent only the context, withholding the question, while it still has the sleep-time memory block
file: `run_stateful_gsm_symbolic.py`
>                if not ablate_question:
>                     final_message = example["stateful_gsm_symbolic_context"] + example["stateful_gsm_symbolic_question"]
>                 else:
>                     final_message = example["stateful_gsm_symbolic_context"]
