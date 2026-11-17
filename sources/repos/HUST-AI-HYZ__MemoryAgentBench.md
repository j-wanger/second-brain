---
repo: HUST-AI-HYZ__MemoryAgentBench
url: https://github.com/HUST-AI-HYZ/MemoryAgentBench
commit: 538026089d1a8a8eff05121d0db89b388f360eba
studied: 2026-11-16
files_read: [README.md, main.py, conversation_creator.py, initialization.py, agent.py, utils/templates.py, utils/eval_other_utils.py, llm_based_eval/longmem_qa_evaluate.py, configs/agent_conf/letta_system.txt, bash_files/sh/run_memagent_rag_agents_chunksize.sh]
---
Benchmark harness (ICLR 2026 paper code) that evaluates memory in LLM agents by feeding long contexts as incremental chunks and then asking questions; compares long-context agents, RAG variants (BM25, embeddings, HippoRAG, RAPTOR, etc.) and agentic memory systems (Letta, mem0, Cognee, Zep). The repo vendors those systems; no result numbers are in the repo (they are in the paper).

## Items

### 1. idea: Judge agent memory on four separate competencies: accurate retrieval, test-time learning, long-range understanding and conflict resolution, rather than one recall score.
file: `README.md`
> Four Core Competencies for Evaluation:
> * Accurate Retrieval (AR)
> 
> * Test-Time Learning (TTL)
> 
> * Long-Range Understanding (LRU)
> 
> * Conflict Resolution (CR)

### 2. technique: Inject once, query many: each long context is split into sentence-preserving token chunks, sent one chunk per turn in memorize mode, the agent state is saved to disk, then all questions for that context are asked against it.
file: `README.md`
> Notably, the team adopted a "inject once, query multiple times" design philosophy—one long text corresponds to multiple questions, significantly improving evaluation efficiency.
file: `initialization.py`
>     if os.path.exists(agent_save_folder):
>         agent.load_agent()
>         print("\n\n Agent loaded...\n\n")
>     else:
>         _memorize_context_chunks(agent, context_chunks, current_context_index, total_contexts_count)
>         agent.save_agent()
file: `initialization.py`
>     for chunk in tqdm(context_chunks, total=len(context_chunks), desc=progress_description):
>         agent.send_message(chunk, memorizing=True)
file: `utils/eval_other_utils.py`
> def chunk_text_into_sentences(text, model_name="gpt-4o-mini", chunk_size=4096):
>     """
>     Split text into chunks of specified token size, preserving sentence boundaries.

### 3. technique: Each memorized chunk is wrapped as a fake dialogue turn with a timestamp in which the assistant acknowledges having read it, so memory systems ingest documents as conversation.
file: `utils/templates.py`
>         'memorize': 'Dialogue between User and Assistant {time_stamp}\\n<User> The following context is the documents I have read: \n{context}\n <Assistant> I have learned the documents and I will answer the question you ask.',

### 4. technique: The long-context baseline keeps only the most recent tokens: when the accumulated context exceeds context_max_length (or the model input limit) it is cut from the front, with a 50000-token buffer check.
file: `agent.py`
>         buffer_length = 50000
>         if self.input_length_limit <= self.context_max_length + buffer_length:
>             self._truncate_context_if_needed(tokenizer)
file: `agent.py`
>         if len(tokenizer.encode(self.context, disallowed_special=())) > self.context_max_length:
>             encoded = tokenizer.encode(self.context, disallowed_special=())
>             self.context = tokenizer.decode(encoded[-self.context_max_length:])

### 5. technique: Conflict resolution is tested with serially numbered facts; the query prompt tells the agent the larger serial number is newer and wins, and to answer from memory rather than world knowledge.
file: `utils/templates.py`
>             'long_context_agent': "Pretend you are a knowledge management system. Each fact in the knowledge pool is provided with a serial number at the beginning, and the newer fact has larger serial number. \n You need to solve the conflicts of facts in the knowledge pool by finding the newest fact with larger serial number. You need to answer a question based on this rule. You should give a very concise answer without saying other words for the question **only** from the knowledge pool you have memorized rather than the real facts in real world. \n\nFor example:\n\n [Knowledge Pool] \n\n Question: Based on the provided Knowledge Pool, what is the name of the current president of Russia? \nAnswer: Donald Trump \n\n Now Answer the Question: Based on the provided Knowledge Pool, {question} \nAnswer:",

### 6. technique: Every agent call returns a standard record of input tokens, output tokens, memory-construction time and query time, so memory methods are compared on cost and latency as well as accuracy.
file: `agent.py`
>         return {
>             "output": output,
>             "input_len": input_tokens,
>             "output_len": output_tokens,
>             "memory_construction_time": memory_time,
>             "query_time_len": query_time,
>         }

### 7. technique: Letta is run in an "insert" mode that writes each chunk straight into archival memory as a passage, bypassing the agent's own memory-writing decisions, alongside a "chat" mode that sends chunks as messages.
file: `agent.py`
>             if self.letta_mode == 'insert':
>                 if memorizing:
>                     self.client.server.passage_manager.insert_passage(
>                         agent_state=self.agent_state,
>                         agent_id=self.agent_state.id,
>                         text=formatted_message,
>                         actor=self.client.user,
>                     )

### 8. technique: LLM-judge prompts are specialised per question type: temporal questions tolerate off-by-one day counts, knowledge-update answers may include stale info if the updated answer is right, and abstention questions check the model declares them unanswerable.
file: `llm_based_eval/longmem_qa_evaluate.py`
>             template = "I will give you a question, a correct answer, and a response from a model. Please answer yes if the response contains the correct answer. Otherwise, answer no. If the response is equivalent to the correct answer or contains all the intermediate steps to get the correct answer, you should also answer yes. If the response only contains a subset of the information required by the answer, answer no. In addition, do not penalize off-by-one errors for the number of days. If the question asks for the number of days/weeks/months, etc., and the model makes off-by-one errors (e.g., predicting 19 days when the answer is 18), the model's response is still correct. \n\nQuestion: {}\n\nCorrect Answer: {}\n\nModel Response: {}\n\nIs the model response correct? Answer yes or no only."
file: `llm_based_eval/longmem_qa_evaluate.py`
>         template = "I will give you an unanswerable question, an explanation, and a response from a model. Please answer yes if the model correctly identifies the question as unanswerable. The model could say that the information is incomplete, or some other information is given but the asked information is not.\n\nQuestion: {}\n\nExplanation: {}\n\nModel Response: {}\n\nDoes the model correctly identify the question as unanswerable? Answer yes or no only."

### 9. instance: Strict exact-match scoring counts correctly formatted but prefixed answers as wrong; the authors flag it and recommend flexible parsing (unmeasured).
file: `README.md`
> > **Note:** For `exact_match`, the parsing is strict — e.g., if the ground-truth label is `"43"` but the model returns `"label: 43"`, it will be counted as incorrect. We recommend flexible parsing when adapting the benchmark to your own pipeline.
