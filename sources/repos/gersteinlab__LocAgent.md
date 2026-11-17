---
repo: gersteinlab__LocAgent
url: https://github.com/gersteinlab/LocAgent
commit: 4935b557326c154bad8e8dcf3747cc8d32d1f387
studied: 2026-11-16
files_read: [README.md, auto_search_main.py, util/prompts/pipelines/auto_search_prompt.py, util/process_output.py, util/cost_analysis.py, plugins/location_tools/repo_ops/repo_ops.py, plugins/location_tools/utils/result_format.py]
---
Research code (ACL 2025) for an LLM agent that localizes the files and functions to change for a GitHub issue by searching and traversing a heterogeneous code graph (contains/imports/invokes/inherits edges) plus BM25 indexes.

## Items

### 1. finding: Graph-guided localization agent with a fine-tuned open 32B model matches proprietary models at ~86% lower cost, reaching 92.7% file-level accuracy and +12% Pass@10 issue resolution
file: `README.md`
> Notably, our method with the fine-tuned Qwen-2.5-Coder-Instruct-32B model achieves comparable results to SOTA proprietary models at greatly reduced cost (approximately 86{\%} reduction), reaching up to 92.7{\%} accuracy on file-level localization while improving downstream GitHub issue resolution success rates by 12{\%} for multiple attempts (Pass@10).
limits: numbers are quoted from the paper abstract embedded in the README; the repo states no sample size, seeds or per-benchmark breakdown; "up to" and "approximately" are the authors' wording; benchmarks offered in the repo are SWE-bench Lite and Loc-Bench.

### 2. technique: Search tool output is sized by match count and entity length: more than 3 name matches are folded to IDs only, and classes or files over 100 lines are shown as a skeleton with a hint to fetch the full entity
file: `plugins/location_tools/repo_ops/repo_ops.py`
> if len(nids) <= 3:
>     node_datas = searcher.get_node_data(nids, return_code_content=True)
file: `plugins/location_tools/utils/result_format.py`
> content_size = node_data['end_line'] - node_data['start_line']
> if content_size <= 100:
>     cur_result += node_data['code_content'] + '\n'
> else:
>     cur_result += f"Just show the structure of this {ntype} due to response length limitations:\n"
file: `plugins/location_tools/utils/result_format.py`
> cur_result += f'Hint: Search `{self.nid}` to get the full content if needed.\n'

### 3. technique: Code search tool falls back in stages: exact graph-node match, then a global name dictionary, then BM25 over entities, then fuzzy matching; test files are refused with a message telling the agent not to search them
file: `plugins/location_tools/repo_ops/repo_ops.py`
> # first: exact match in graph
> if searcher.has_node(term):
file: `plugins/location_tools/repo_ops/repo_ops.py`
> # second: search in global name dict
file: `plugins/location_tools/repo_ops/repo_ops.py`
> # third: bm25 search (entity + content)
file: `plugins/location_tools/repo_ops/repo_ops.py`
> module_nids = fuzzy_retrieve(term, graph=get_graph(), similarity_top_k=3)
file: `plugins/location_tools/repo_ops/repo_ops.py`
> result += f'No results for test files: `{term}`. Please do not search for any test files.\n\n'

### 4. technique: An invalid entity name passed to the graph-traversal tool returns up to 5 BM25 candidate entity IDs as a hint instead of a bare error
file: `plugins/location_tools/repo_ops/repo_ops.py`
> hints += f'The entity name `{root}` is invalid. Based on your input, here are some candidate entities you might be referring to:\n'
> for module in module_datas[:5]:

### 5. technique: Agent loop guards: at the iteration cap (default 20) a user turn forces final output; an identical repeated response gets "Don't repeat"; a plain message without a tool call gets a canned user turn demanding self-verification and forbidding asking for human help
file: `auto_search_main.py`
> max_iteration_num=20,
file: `auto_search_main.py`
> 'content': 'The Maximum number of interation has been reached, please generate your final output with required format and use <finish></finish> to exit.'
file: `auto_search_main.py`
> if last_message and response.choices[0].message.content == last_message:
>     messages.append({
>         "role": "user",
>         "content": "OBSERVATION:\n" + "Don't repeat your response.\n" + fake_user_msg,
file: `util/prompts/pipelines/auto_search_prompt.py`
> 'Verify if the found locations contain all the necessary information to address the issue, and check for any relevant references in other parts of the codebase that may not have appeared in the search results. '
file: `util/prompts/pipelines/auto_search_prompt.py`
> 'IMPORTANT: YOU SHOULD NEVER ASK FOR HUMAN HELP.\n'

### 6. technique: Several independent localization runs (default 2, temperature 1) are merged into one ranked list by majority vote or by summed reciprocal rank
file: `auto_search_main.py`
> parser.add_argument("--num_samples", type=int, default=2)
file: `auto_search_main.py`
> 'temp': 1,
file: `util/process_output.py`
> if ranking_method == "majority":
>     """Rank files based on their frequency of occurrence"""
>     loc_counts = Counter(flat_locs)
file: `util/process_output.py`
> for rank, loc in enumerate(sample_locs, start=1):
>     locs_weights[loc] += 1 / rank

### 7. technique: Each localization attempt runs in a subprocess with a wall-clock timeout; timeouts and context-window overflows consume one of a bounded number of attempts, while bad-request errors retry
file: `auto_search_main.py`
> process.join(timeout=args.timeout)
> if process.is_alive():
file: `auto_search_main.py`
> except litellm.exceptions.ContextWindowExceededError as e:
>     logger.warning(f'{e}. Try again.')
>     max_attempt_num = max_attempt_num - 1
