---
repo: ZJU-ACES-ISE__greprag
url: https://github.com/ZJU-ACES-ISE/greprag
commit: 31a6875213540ae60c26ea8e4782d0707248b405
studied: 2026-11-16
files_read: [README.md, prompt_builder/README.md, prompt/simple_prompt.txt, prompt/deepseek_prompt.txt, grep_dedup/deepseek_generate_grep.py, grep_dedup/inference.py, grep_train/claude_generate.py, prompt_builder/augment_with_cfc.py, scripts/eval_metric.py]
---
Research code for GrepRAG: repository-level code completion where an LLM writes ripgrep commands to retrieve cross-file context, followed by re-ranking, deduplication and a token budget.

## Items

### 1. idea: Index-free lexical retrieval, with the model writing grep commands itself, can rival semantic or graph-index RAG for repository code completion, because it returns lexically precise fragments near the completion site; its failure modes are noisy high-frequency keywords and fragmentation at truncation boundaries.
file: `README.md`
> Our preliminary experiments show that even this basic implementation achieves performance comparable to sophisticated graph-based baselines. Further analysis reveals that its effectiveness stems from retrieving code fragments that are lexically precise and spatially closer to the completion site. However, we identify key limitations of this approach, including sensitivity to noisy matches caused by high-frequency ambiguous keywords and context fragmentation due to rigid truncation boundaries.

### 2. finding: GrepRAG reports 7.04–15.58% relative improvement in code exact match over the best baseline on CrossCodeEval, and says it consistently outperforms SOTA on CrossCodeEval and RepoEval_Updated.
file: `README.md`
> Extensive evaluation on CrossCodeEval and RepoEval_Updated demonstrates that GrepRAG consistently outperforms state-of-the-art (SOTA) methods. In particular, on CrossCodeEval, GrepRAG achieves 7.04–15.58% relative improvement in code exact match (EM) over the best baseline.
limits: none stated in the repo (models, baselines, number of runs and per-setting numbers are not given in the README; the README's "identifier-weighted re-ranking" does not match the code, which uses plain BM25 over whitespace tokens)

### 3. technique: The LLM returns at most 10 ripgrep commands as strict JSON, each covering a different angle with 10–20 lines of context; they run in parallel with a 30-second timeout, the current file is excluded, and rg --json output is cut into per-match snippets.
file: `grep_dedup/deepseek_generate_grep.py`
> 8. **Return no more than 10 commands**. If multiple candidates exist, select the top 10 most relevant.
file: `grep_dedup/deepseek_generate_grep.py`
>      - **Important:** Always include `-C <N>` or `--context <N>` to retrieve a larger number of surrounding lines (e.g., 10–20) to capture enough code context if it helps understand code usage or structure.
file: `grep_dedup/deepseek_generate_grep.py`
> GREP_TIMEOUT = 30  # seconds for ripgrep/ast-grep runs
file: `grep_dedup/deepseek_generate_grep.py`
>         cmd += f" --json > {temp_json_path}"
>         if "rg " in cmd:
>             cmd += f" --glob '!{current_file}'"

### 4. technique: Post-retrieval pipeline: BM25 rerank against the prompt keeping max(100, half the matches), merge overlapping line ranges per file, rerank again to the top 10, then add snippets until 4096 tokens (the last one kept whole).
file: `grep_dedup/deepseek_generate_grep.py`
>                     top_k = max(100, int(data["total_match_count"] * 0.5))
>                     stage1 = rerank_matches(all_matches, prompt, top_k)
>                     merged_matches = merge_overlapping_segments(stage1)
>                     reranked = rerank_matches(merged_matches, prompt, top_k=10)
>                     limited_matches = select_matches_by_token_budget(reranked, budget=4096)
file: `grep_dedup/deepseek_generate_grep.py`
>     The last added snippet is kept whole even if it makes the total exceed the budget.

### 5. technique: Prompt assembly under fixed budgets: the incomplete code is truncated from the left (keep the cursor end), retrieved context from the right (keep top-ranked), with defaults of 16384 model tokens, 12800 for cross-file context and 300 for generation.
file: `grep_dedup/inference.py`
>     # left truncate original prompt
>     prompt = truncate(prompt, prompt_budget, tokenizer, 'left')
> 
>     if cross_file_context is not None:
>         # right truncate cross file context string
>         cross_file_context = truncate(cross_file_context, cross_file_budget, tokenizer, 'right')
file: `grep_dedup/inference.py`
>         default=16384,
file: `grep_dedup/inference.py`
>         default=12800,
file: `grep_dedup/inference.py`
>         '--generation_max_tokens', type=int, default=300,

### 6. technique: Distill the query-writing skill: a frontier model (Claude) generates grep commands on RepoBench, and that data trains a 0.6B Qwen3 model to write the commands instead.
file: `README.md`
> - **Option B**: train your own Qwen3-0.6B grep generator using the provided training/distillation data and the steps below.
file: `README.md`
> Generate distilled data from RepoBench with Claude (saved under `grep_train/repobench_data/grep_data`):

### 7. instance: Model-written shell commands are executed with shell=True; the only restriction ("must start with rg") is in the prompt and is not enforced in code. (unmeasured)
file: `grep_dedup/deepseek_generate_grep.py`
>         # use shell to allow complex commands generated by LLM (careful)
file: `grep_dedup/deepseek_generate_grep.py`
>         proc = subprocess.run(cmd, cwd=repo_path, shell=True, capture_output=True, text=True, timeout=timeout)
file: `grep_dedup/deepseek_generate_grep.py`
>    - The value of `"command"` must start with `rg `
