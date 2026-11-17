---
repo: parsaalian__autoe2e
url: https://github.com/parsaalian/autoe2e
commit: 6f5360594ef64af1bd311b43977639fdab3fd24e
studied: 2026-11-16
files_read: [README.md, baseline-prompts.md, main.py, autoe2e/infer_utils.py, autoe2e/prompts.py, autoe2e/llm_api_call.py, autoe2e/loop_utils.py, autoe2e/manual_ndd.py, autoe2e/utils/__init__.py]
---
Research code for AutoE2E, an LLM-driven web crawler that infers user-facing features from page states and action elements, stores them in a vector-indexed feature database, and uses them to drive end-to-end test generation. The repo holds no reported numbers (the paper is not included).

## Items

### 1. technique: Before executing a browser action, a cheap model (Haiku) classifies the element as critical/irreversible; critical actions are skipped but still mined for features
file: `autoe2e/prompts.py`
> A critical action is an action that its effects are irreversible, such as deleting an account or making a purchase.
> Please return a boolean value indicating if the element is a critical action. The boolean should be in Python format (True or False).
file: `autoe2e/infer_utils.py`
> def is_action_critical(action: Action) -> bool:
>     element_html = action.get_element().outerHTML
> 
>     res = haiku_chain(
>         CRITICAL_ACTION_SYSTEM_PROMPT,
file: `main.py`
> is_critical = is_action_critical(action)
>         
>         if not is_critical:

### 2. technique: LLM-inferred items are deduplicated by embedding search (top 5 from 50 candidates) followed by an LLM same-or-different judgment that merges matches into one record and repoints references
file: `autoe2e/infer_utils.py`
> 'queryVector': embedding, 
>                 'limit': 50,
>                 'numCandidates': 200
file: `autoe2e/infer_utils.py`
> '$limit': 5
file: `autoe2e/infer_utils.py`
> # remove other documents as they are duplicates of the initial one
file: `autoe2e/prompts.py`
> Given a description of a software feature and a list of other software feature descriptions, your task is to determine if the initial feature matches any features in the list.

### 3. technique: Each page state is compressed into a 1-2 sentence abstract purpose, built from a screenshot plus the previous state's summary and action, and that summary (not raw DOM) is the context for later per-element inference
file: `autoe2e/prompts.py`
> * Brevity: Keep the description concise (aim for 1-2 sentences).
> * Abstraction: Avoid specific details or variable names. Use general terms to describe the content and function. (Example: Instead of "a page showing results for searching for a TV," say "a page displaying search results for a product query.")
file: `autoe2e/infer_utils.py`
> "previous_state": "None. This is the first state." if prev_state is None else prev_state.get_context(),

### 4. technique: LLM-ranked candidates get a log-geometric score by rank (p=0.4); scores accumulate across observations and the agent explores the highest-scoring unfinished item next, at its deepest known action
file: `autoe2e/utils/__init__.py`
> def geometric_score(rank, p=0.4, max_rank=4):
>     if rank is not None:
>         return np.log(((1 - p) ** rank) * p)
file: `autoe2e/loop_utils.py`
> # select a random action that has the highest depth, because this is likely closer to finalizing

### 5. technique: HTML passed to the model is stripped of all attributes except an allowlist before prompting, reducing tokens per element
file: `autoe2e/utils/__init__.py`
> for attr in list(child.attrs):
>                 if attr not in KEEP_ATTRIBUTES:
>                     del child[attr]
