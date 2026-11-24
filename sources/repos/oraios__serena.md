---
repo: oraios__serena
url: https://github.com/oraios/serena
commit: ede329aaf0c824bea75455a2926f01420d7aa620
studied: 2026-11-16
files_read: [README.md, docs/04-evaluation/000_evaluation-intro.md, docs/04-evaluation/010_methodology.md, docs/04-evaluation/030_results/000_evaluation-results.md, docs/04-evaluation/030_results/010_cc_on_tianshou.md, docs/02-usage/045_memories.md, src/serena/resources/memory_maintenance.md, src/serena/memories/memory_manager.py, src/serena/tools/tools_base.py, src/serena/util/text_utils.py, src/serena/repl/api/lsp_api.py, src/serena/hooks.py, src/serena/resources/config/contexts/claude-code.yml]
---
Serena is an MCP server that gives coding agents symbol-level (LSP or JetBrains-backed) navigation and editing tools, plus a Markdown memory layer, and ships per-client contexts and hooks to steer agents toward those tools.

## Items

### 1. finding: Symbolic edits lose on small edits (~4.5x more payload) but win on full rewrites (~2x) and cross-file renames (~8x) versus substring Edit
file: `docs/04-evaluation/030_results/010_cc_on_tianshou.md`
> | 1-line change in 13-line method | ~550 chars (full body) | ~120 chars | Edit (~4.5×) |
> | 19-line medium rewrite | ~550 chars | ~1000 chars | Serena (~1.8×) |
> | 55-line full rewrite | ~2200 chars | ~4400 chars | Serena (~2×) |
> | Cross-file rename (4 files) | ~100 chars | ~800 chars (4 Edit calls) | Serena (~8×) |
file: `docs/04-evaluation/030_results/010_cc_on_tianshou.md`
> **Codebase:** [Tianshou](https://github.com/thu-ml/tianshou) — a Python reinforcement learning library (~26K lines, 43 source files)  
limits: self-evaluation by Claude Opus 4.6 (medium) in Claude Code on one codebase, one-shot; methodology doc states "Single-shot variance means a second run of the same agent could produce different task selections and slightly different verdicts" and only the JetBrains backend was evaluated; vendor-run.

### 2. idea: Evaluate a tool augmentation by having the agent run each task with both toolsets and classify every delta, with negative and neutral results required
file: `docs/04-evaluation/010_methodology.md`
> For every task, the agent executes the full end-to-end workflow using **both** toolsets (Serena's semantic
> tools and its own built-in tools), applies real edits verified via `git diff`, and records call counts,
> payload sizes and prerequisite steps. Edits are reverted after each experiment to keep the working tree clean.
file: `docs/04-evaluation/010_methodology.md`
> every finding as a positive delta, a neutral/negative delta, or out of scope. The prompt
> explicitly requires reporting negative deltas and cases where Serena offers no improvement,
> structurally counterbalancing any tendency to favour the tool being evaluated.

### 3. technique: Over-limit tool output is replaced by the first of a list of progressively shorter renderings that fits, prefixed with a too-long notice (e.g. references → without context → per-file counts → total count)
file: `src/serena/util/text_utils.py`
> if (n_chars := len(result)) > max_answer_chars:
>             too_long_msg = (
>                 f"The answer is too long ({n_chars} characters). " + "You can adjust your query or raise the max_answer_chars parameter."
>             )
>             if shortened_result_factories is not None:
>                 # try each shortening closure in order;
>                 for make_shorter in shortened_result_factories:
>                     shortened = make_shorter()
>                     candidate = f"{too_long_msg}\n{shortened}"
>                     if len(candidate) <= max_answer_chars:
>                         return candidate
file: `src/serena/repl/api/lsp_api.py`
> return self._limit_length(result, shortened_result_factories=[make_refs_without_context, make_per_file_counts, make_summary])

### 4. technique: A PreToolUse hook denies the 3rd consecutive grep or file read (4 mixed) with a reminder to use symbolic tools, resets the counter, and rate-limits itself to one deny per 120 seconds
file: `src/serena/hooks.py`
> _GREP_USES_THRESHOLD = 3
>         _READ_FILE_USES_THRESHOLD = 3
>         # threshold for the combined "non-symbolic" counter that catches mixed sequences of grep+read
>         _NON_SYMBOLIC_USES_THRESHOLD = 4
file: `src/serena/hooks.py`
> _MIN_DENY_INTERVAL_SECONDS = 120
file: `src/serena/hooks.py`
> permission_decision_reason="Too many consecutive grep calls without using symbolic tools. "
>             "You can continue using grep now if needed, the counter was reset.",

### 5. technique: Per-client context files exclude the MCP tools that duplicate the host agent's built-ins and inject a client-specific prompt forbidding built-in Read/Edit for code discovery
file: `src/serena/resources/config/contexts/claude-code.yml`
> excluded_tools:
>   - create_text_file
>   - read_file
>   - execute_shell_command
>   - find_file
>   - list_dir
>   - search_for_pattern
file: `src/serena/resources/config/contexts/claude-code.yml`
>   - Read           -> FORBIDDEN for discovery. Use get_symbols_overview, then find_symbol with include_body. 

### 6. instance: Agent memory as plain Markdown files with only the name list given up front, a `mem:core` root linking to focused memories, no search index and no harness injection (unmeasured)
file: `docs/02-usage/045_memories.md`
> 3. **Progressive disclosure.** Agents receive the full memory *name list* up
>    front as part of their initial instructions; any further references are described inside
>    the memory content itself - typically a `mem:core` entry point pointing at focused
>    memories. The agent decides what to read based on names plus the references it has
>    already seen.
> 4. **Prefer references to search.** Given an intelligent agent and well-structured references, search is
>    unnecessary - and it adds noise: any retrieval method (lexical or semantic)
>    produces both false positives and false negatives. Explicit, name-based references
>    decided by the agent are deterministic and avoid both error modes. Basic search via regex/grep
>    is sufficient to complement the references when needed and is available to any agent.
> 5. **Prefer deliberate reads to triggers.** The agent decides what to read and when. The harness does
>    not inject memory content on the agent's behalf.
file: `src/serena/resources/memory_maintenance.md`
> Add or update memories only with stable, non-obvious project conventions that avoid complex rediscovery in the future.
> Do not add: quick-read facts; generic language/framework knowledge; one-off task notes; volatile line-level details; behavior likely to change soon.

### 7. technique: Renaming a memory rewrites every `mem:OLD` reference in all writable memories; references in read-only memories are left and reported as stale by an integrity check
file: `src/serena/memories/memory_manager.py`
> Renames a memory and updates every ``mem:OLD_NAME`` reference in the memories which
>         accept writes in the given context.
file: `src/serena/memories/memory_manager.py`
> for memory_name in target_names:
>             content = self.load_memory(memory_name)
>             updated_content, n_replacements = self.rename_references_to_memory(content, old_name, new_name)
>             if n_replacements > 0:
>                 self.save_memory(memory_name, updated_content, is_tool_context=is_tool_context)

### 8. finding: Dropped "minimal indentation" logic from code-editing tools because LLMs did not understand it; empty-line insertion is now mostly controlled by the LLM (the case to avoid)
file: `CHANGELOG.md`
> * **Improved editing tools**: The editing logic was simplified and improved, making it more robust.
>    * The "minimal indentation" logic was removed, because LLMs did not understand it.
>    * The logic for the insertion of empty lines was improved (mostly controlled by the LLM now)
limits: none stated (no models or measurements named)
