---
repo: allenai__sera-cli
url: https://github.com/allenai/sera-cli
commit: edf8f99d25a15c94164c792b2ab2be422acc3914
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, src/sera/main.py, src/sera/deploy.py]
---
A local translation proxy that lets Claude Code drive an open coding model (SERA) that was fine-tuned on SWE-agent's tool schema and output format, served by vLLM. The interesting part is how it keeps the model inside its training distribution while running in a different harness.

## Items

### 1. idea: A model fine-tuned on one harness's tools can run in another harness through a two-way adapter that maps tool calls out and maps history back, so the model only ever sees its training tool vocabulary.
file: `CLAUDE.md`
> This is a translation proxy that enables Claude Code CLI to work with models fine-tuned on SWE-agent format (from swe-bench). It translates between:
> - **Anthropic API format** (what Claude Code sends) ↔ **OpenAI API format** (what vLLM serves)
> - **Claude Code tools** (Read, Edit, Write, Bash) ↔ **SWE-agent tools** (str_replace_editor, bash)

### 2. technique: Outgoing SWE-agent calls are mapped to Read/Write/Edit/Bash (directory view becomes a find with maxdepth 2), and Claude Code tool calls in the history are reverse-mapped back to str_replace_editor/bash; `submit` becomes end_turn.
file: `src/sera/main.py`
> def reverse_map_tool_call(name: str, input_args: dict) -> tuple[str, dict]:
>     """Map Claude Code tool call back to SWE-agent format for historical messages.
> 
>     This ensures the model sees consistent SWE-agent tool names in conversation history.
>     """
file: `src/sera/main.py`
> def map_tool_call(name: str, input_args: dict, tool_id: str) -> dict | None:
>     """Map SWE-agent tool call to Claude Code tool, storing context for result formatting.
> 
>     Returns None for 'submit' tool to signal task completion (triggers end_turn).
>     """

### 3. technique: Tool results are rewritten into the training-time output format: harness-injected system-reminder blocks are stripped, line-number arrows become tabs, and a successful edit returns a cat -n snippet with 4 lines of context.
file: `src/sera/main.py`
>     Claude Code injects <system-reminder>...</system-reminder> blocks
>     into tool results, which are not part of the SWE-agent format.
file: `src/sera/main.py`
>                     # Extract snippet with 4 lines before and after (SWE-agent's SNIPPET_LINES = 4)
>                     snippet_lines = 4

### 4. technique: Each formatted tool result is cached by tool_call_id; on later turns historical results come from the cache instead of being re-derived from files that may have changed, so the replayed history stays byte-stable.
file: `src/sera/main.py`
> # Cache for formatted tool results: {tool_call_id: formatted_content}
> # This allows us to reuse formatting for historical messages without re-reading files
> tool_result_cache: dict[str, str] = {}
file: `src/sera/main.py`
>     # IMPORTANT: Check pending_tool_calls FIRST to distinguish current vs historical
>     # Current tool results need fresh file reads; cache should ONLY be used for historical

### 5. technique: On a context-overflow error the proxy parses the token counts, retries once with max_tokens set to remaining space minus 100; below 1024 remaining tokens it returns an in-band message telling the user to /compact or /clear.
file: `src/sera/main.py`
>                                 # If fewer than 1024 tokens available, not enough for useful output
>                                 if available_tokens < 1024:
file: `src/sera/main.py`
>                                 # Calculate max_tokens that fits, with 100 token buffer
>                                 new_max_tokens = available_tokens - 100
file: `src/sera/main.py`
>                                         f"Use `/compact` to continue the conversation or `/clear` to start a new conversation.",

### 6. technique: Training-environment artifacts are bridged rather than retrained away: paths under /testbed (the training working directory) are rewritten to the real CWD, and prior assistant text is re-wrapped in think tags as in training.
file: `src/sera/main.py`
>     The model was trained with /testbed/ as the working directory,
>     but we need paths relative to the actual CWD.
file: `src/sera/main.py`
>         # Wrap assistant text in <think> tags for model consistency

### 7. instance: The system prompt is kept to one generic line because the serving chat template injects the tool definitions; tool instructions live in the tool descriptions instead (unmeasured).
file: `CLAUDE.md`
> The system prompt is kept minimal ("You are a helpful assistant...") since vLLM handles tool injection. The `<think>` tags in model output are reasoning; actual tool invocations are in `<tool_call>` tags.
