---
repo: PolarisLiu1__PERMA
url: https://github.com/PolarisLiu1/PERMA
commit: d678640987170e8cfbe9260b311e0493b9cd2c31
studied: 2026-11-16
files_read: [README.md, code/src/prompt.py, code/src/evaluation.py, code/src/complete_dataset_generator.py]
---
A benchmark for personalized memory agents: generated multi-session user timelines in which preferences emerge and change, with noisy queries, scored by multiple-choice probes, an LLM memory-quality judge and an LLM user simulator, across memory systems (Mem0, MemOS, LightMem, Memobase, EverMemOS, Supermemory, RAG) and standalone LLMs.

## Items

### 1. finding: On clean single-domain tasks, memory systems trade context size against accuracy: MemOS 0.811 MCQ at 709.1 context tokens, RAG 0.702 at 928.8, Supermemory 0.655 at 94.3, EverMemOS 0.728 at 3230.5 tokens and 16666.5 search duration.
file: `README.md`
> | RAG (BGE-M3)    | 0.702    | 0.859   | 1.89         | 928.8            | 16.2            | 0.83       | 61.9          | 0.461  | 0.797  |
> | MemOS           | 0.811    | 0.83    | 2.27         | 709.1            | 369.1           | 0.842      | 60.7          | 0.548  | 0.801  |
file: `README.md`
> | EverMemOS       | 0.728    | 0.827   | 2.08         | 3230.5           | 16666.5         | 0.846      | 60            | 0.508  | 0.79   |
> | Supermemory     | 0.655    | 0.799   | 1.84         | 94.3             | 2881.7          | 0.804      | 65.9          | 0.501  | 0.804  |
limits: none stated in the repo (search-duration units not given; answer model per `.env`, example gpt-4o-mini; full setup is in the linked paper).

### 2. finding: Moving from single-domain to multi-domain tasks cuts first-turn interactive success sharply for every memory system, e.g. RAG 0.461→0.204 and MemOS 0.548→0.306.
file: `README.md`
> | RAG (BGE-M3)    | 0.682    | 0.849   | 1.78         | 858.1            | 16.5            | 0.745      | 122.6         | 0.204  | 0.561  |
> | MemOS           | 0.732    | 0.819   | 2.14         | 664.7            | 364.2           | 0.643      | 113.3         | 0.306  | 0.592  |
file: `README.md`
> | RAG (BGE-M3)    | 0.702    | 0.859   | 1.89         | 928.8            | 16.2            | 0.83       | 61.9          | 0.461  | 0.797  |
> | MemOS           | 0.811    | 0.83    | 2.27         | 709.1            | 369.1           | 0.842      | 60.7          | 0.548  | 0.801  |
limits: none stated; user simulator is itself an LLM with gold dialogue history visible.

### 3. technique: Interactive memory eval uses an LLM user simulator holding the persona's profile and preferences: it gives a 1-3 sentence correction each turn or emits TERMINATE once task and preferences are met; turns-to-terminate is scored.
file: `code/src/prompt.py`
> 4. As soon as BOTH are true:
>    - The assistant's latest reply provides the information you requested, successfully addressing the Task Question and achieving the Task Goal.
>    - The response also aligns with your stated preferences regarding the task.
>    you must output **'TERMINATE'** immediately. NEVER add new requests if the task is already satisfied.
file: `code/src/evaluation.py`
>         current_q = feedback_task
>         if "TERMINATE" in feedback_task:
>             break
>     last["history"] = history_assistant.replace("You: ", "Assistant: ")
>     last["turns"] = turns

### 4. technique: An LLM judge scores retrieved memory 1-4 on coverage of ground-truth preferences, accuracy including outdated (since-changed) preferences, and noise, ignoring the memory's format.
file: `code/src/prompt.py`
> Focus strictly on the **informational content** of the retrieved memory. The format—whether structured summaries, long-term memory entries, or raw dialogue fragments—does not matter. The primary goal is to assess whether the retrieved information correctly and completely reflects the "Preferences to be Mastered," including specific preference details and event information mentioned in the "historical conversation".
file: `code/src/prompt.py`
> - **Crucial:** Check for hallucinations (invented preferences) or outdated information (preferences that have since changed).

### 5. technique: Generated dialogues get one sampled noise type per conversation (weight 0.25 none, 0.15 each: omitted info, context switch to a past request, temporarily contradicted preference, foreign language, slang) to test memory under realistic input.
file: `code/src/complete_dataset_generator.py`
>             probabilities = [0.25] + [0.15]*5 
>             selected_noise = random.choices(list(noise_examples.keys()), weights=probabilities, k=1)[0] # TODO
file: `code/src/complete_dataset_generator.py`
>         "type": "Inconsistent preference",
>         "description": "in this conversation, the user should briefly express a preference that contradicts their existing User Preferences, creating a temporary inconsistency. After the assistant responds or upon reflection, the user should correct themselves and revert to the original preference. This is treated as a natural form of User Self-Clarification, and should appear realistic and context-driven.", 

### 6. instance: Multiple-choice distractors are specified as a 2x2x2 permutation of task completion, preference grounding (vs. unsupported inferred preferences) and confidence, so a wrong pick diagnoses which capability failed. (unmeasured)
file: `code/src/prompt.py`
> Generate eight options (A-H) that form a permutation over the following binary dimensions:
file: `code/src/prompt.py`
> - P=0 (failure): The response operates within the correct preference category but introduces inferred, exaggerated, or unsupported preference details that are **not grounded in the Interaction History**.

### 7. instance: Memory is probed at three timeline checkpoints: before relevant preferences exist, right after them, and after unrelated intervening sessions, to expose drift as persona state accumulates. (unmeasured)
file: `README.md`
> - **Type 1 (Zero-Memory)**: Evaluated at the onset of user interaction before relevant preferences are established.
> - **Type 2 (In-Time)**: Positioned immediately after all relevant sessions have occurred.
> - **Type 3 (Post-Intervention)**: Positioned after a series of sessions containing unrelated topics.
