---
repo: microsoft__SWE-Edit
url: https://github.com/microsoft/SWE-Edit
commit: 60ca6730714670a91bd6a48a53356be85e145248
studied: 2026-11-16
files_read: [README.md, evaluation/swebench-verified/README.md, evaluation/swebench-verified/prompt_short.j2, src/sweedit/tools/llm_editor.py, src/sweedit/tools/str_replace_editor_v2.py, src/sweedit/tools/str_replace_editor.py, src/sweedit/tools/execute_bash.py, src/sweedit/tools/descriptions/llm_editor.md, src/sweedit/tools/descriptions/llm_file_editor_prompt.txt, src/sweedit/tools/descriptions/llm_file_viewer_prompt.txt, src/sweedit/tools/descriptions/execute_bash.md, src/sweedit/tools/descriptions/finish.md, src/sweedit/core/context_manager.py, src/sweedit/core/agenthub/swebench_agent.py, src/sweedit/core/agent.py]
---
SWE-Edit is a research scaffold for SWE-bench agents that replaces the usual view/str_replace file tool with two LLM sub-agents: a viewer that returns only query-relevant line ranges of a file, and an editor that turns a natural-language edit instruction into search/replace blocks. The README also describes a GRPO-trained editor that chooses between find-replace and whole-file rewrite; the repo code contains only the prompted editor (the mode choice is an instruction in the editor prompt), not the training.

## Items

### 1. finding: On SWE-bench Verified (500 instances, 3 runs), viewer+editor sub-agents raised resolved rate from 69.9% to 72.0%, cut cost from $243.7 to $200.1 (-17.9%), and raised edit success from 93.4% to 96.9%.
file: `README.md`
> **Table 1**: Main results comparing baseline vs. SWE-Edit on SWE-bench Verified (500 instances, 3 runs).
file: `README.md`
> | Baseline      | 69.9         | 243.7    | 93.4             |
> | SWE-Edit      | **72.0 (+2.1)** | **200.1 (-17.9%)** | **96.9 (+3.5)** |
limits: 500 instances, 3 runs; main-agent and sub-agent models are not stated next to the table (the eval README example uses gpt-5-mini for editor and viewer); whether the SWE-Edit row uses the GRPO-trained editor is not stated in the repo; no variance reported.

### 2. idea: Code editing through one tool couples reasoning with format-sensitive generation and fills the main agent's context with whole files; splitting viewing and editing into sub-agents keeps the main context to task-relevant snippets.
file: `README.md`
> SWE-Edit addresses the context coupling problem in traditional code editing interfaces through:
file: `README.md`
>    - **Viewer Subagent**: Extracts task-relevant code snippets on demand, eliminating context pollution
>    - **Editor Subagent**: Executes modifications from natural language instructions, decoupling reasoning from format-sensitive generation

### 3. technique: Query-scoped file view: viewing a file requires a natural-language query; a separate (cheaper) model gets the numbered file and returns JSON line ranges, which are clamped, merged when within 3 lines, and shown with "lines omitted" markers.
file: `src/sweedit/tools/llm_editor.py`
>         # If no query provided, require one
>         if query is None:
>             return "ERROR: Parameter `query` is required for `view` command when viewing a file."
file: `src/sweedit/tools/llm_editor.py`
>             # Merge if overlapping or adjacent (within 3 lines)
>             if start <= last_end + 3:
file: `src/sweedit/tools/descriptions/llm_file_viewer_prompt.txt`
> OUTPUT FORMAT:
> You must output your response as a JSON array of line ranges. Each range is an array of two integers [start_line, end_line] (inclusive, 1-indexed).

### 4. technique: Instruction-to-edit sub-agent: the main agent sends only an instruction; the editor model sees the full file and emits SEARCH/REPLACE blocks (empty SEARCH = whole-file rewrite), each applied only if found exactly once; the main agent gets back only changed regions with 2 lines of context.
file: `src/sweedit/tools/descriptions/llm_file_editor_prompt.txt`
> 3. If the SEARCH block is empty (no content between <<<<<<< SEARCH and =======), it means you want to REWRITE THE ENTIRE FILE with the content in the REPLACE block
> 4. Each SEARCH block must be unique in the file - if there are multiple matches, include more context
file: `src/sweedit/tools/llm_editor.py`
>             # Check for multiple occurrences
>             occurrences = new_content.count(search_block)
>             if occurrences > 1:
>                 return f"ERROR: Found {occurrences} occurrences of the search block."
file: `src/sweedit/tools/llm_editor.py`
>         context = 2  # lines of context before/after changes

### 5. technique: Cost accounting split by role: the context manager tracks main-agent noncached vs cached input, output, reasoning tokens, peak context size and rounds, and keeps separate token counters for editor and viewer sub-agent calls.
file: `src/sweedit/core/context_manager.py`
>             "total_noncached_input_tokens": 0,
>             "total_cached_input_tokens": 0,
>             "total_output_tokens": 0,  # Total decode work (sum all rounds)
>             "total_reasoning_tokens": 0,  # Sum of all reasoning tokens (subset of output)
>             "peak_context_size": 0,  # Maximum context size seen (capacity limit / memory bound)
>             "num_rounds": 0,  # Number of LLM API calls (iteration complexity)
file: `src/sweedit/core/context_manager.py`
>         # LLM editor token tracking (separate from main agent)

### 6. technique: Shell tool output is capped at 50_000 characters per stream and 2_000 characters per line, with a truncation marker and a note telling the agent the limit was hit.
file: `src/sweedit/tools/execute_bash.py`
> MAX_OUTPUT_CHARS = 50_000
> MAX_LINE_LENGTH = 2_000
file: `src/sweedit/tools/execute_bash.py`
>                 metadata.append(f"[Output truncated: exceeded {MAX_OUTPUT_CHARS} character limit]")
