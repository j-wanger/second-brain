---
repo: stanford-iris-lab__meta-harness-tbench2-artifact
url: https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact
commit: 57fefdb2ff84af3fd81b69d67814acbe69bd0743
studied: 2026-11-16
files_read: [README.md, agent.py, anthropic_caching.py, prompt-templates/terminus-kira.txt, pyproject.toml]
---
A Terminal-Bench 2.0 coding-agent harness (extends Terminus-KIRA / Harbor Terminus-2) found by automated harness evolution; its main addition is injecting an environment snapshot into the first prompt.

## Items

### 1. finding: The harness scores 76.4% on Terminal-Bench 2.0 (89 tasks x 5 trials, Claude Opus 4.6): Easy 100.0 (N=4), Medium 81.1 (N=55), Hard 64.7 (N=30).
file: `README.md`
> 76.4% on Terminal-Bench 2.0 (89 tasks × 5 trials, Claude Opus 4.6).
>
> | Split  | N  | Score |
> |--------|---:|------:|
> | Easy   |  4 | 100.0 |
> | Medium | 55 |  81.1 |
> | Hard   | 30 |  64.7 |
> | **All**| 89 |**76.4**|
limits: single model (Claude Opus 4.6), 5 trials per task; no ablation separating the bootstrap from the Terminus-KIRA base; "More details coming soon" on the evolution method.

### 2. technique: Environment bootstrapping: one guarded compound shell command (15s exec, 20s wait) gathers pwd, /app listing (capped at 20 of >25 entries), language/tool versions, package managers and memory, injected into the first prompt; any failure returns empty.
file: `agent.py`
> "Gather a compact environment snapshot to eliminate early exploration turns.
>
>         Returns a short text block with working directory, file listing,
>         available languages, and package managers. On any failure, returns
>         empty string so the agent falls back to normal exploration.
file: `agent.py`
> env.exec(command=bootstrap_cmd, timeout_sec=15),
>                 timeout=20,
file: `agent.py`
>             elif len(ls_lines) > 25:
>                 parts.append(
>                     f"/app contents ({len(ls_lines)} entries):\n"
>                     + "\n".join(ls_lines[:20])
file: `README.md`
> This saves 2-5 early exploration turns that the agent normally spends on `ls`, `which python3`, etc.

### 3. technique: Two-step task completion: the first task_complete call returns a checklist (requirements, changing values, test/QA/user perspectives) with the original task and terminal state; only a second consecutive call ends the episode.
file: `agent.py`
> "Are you sure you want to mark the task as complete?\n\n"
>             "[!] Checklist\n"
>             "- Does your solution meet the requirements in the original task above? [TODO/DONE]\n"
file: `agent.py`
>                 if is_task_complete and was_pending_completion:
>                     return episode + 1

### 4. technique: Marker-based early completion: after each command a unique echo marker is sent; the harness polls the pane and moves on when the marker appears instead of waiting the model-chosen duration, then strips marker lines before the model sees output.
file: `agent.py`
>         Sends a unique echo marker after each command. If the marker appears in
>         the output before duration_sec, we move on immediately instead of waiting
>         for the full duration. This reduces unnecessary wait time for fast commands.
file: `agent.py`
>         # Filter out marker lines from output so LLM sees clean output

### 5. technique: Context overflow recovery: on context-length error, unwind messages to free 4000 tokens, summarize for handoff; if summarization fails, fall back to the original instruction plus the last 1000 characters of the screen.
file: `agent.py`
>             self._unwind_messages_to_free_tokens(chat, target_free_tokens=4000)
file: `agent.py`
>                 limited_screen = current_screen[-1000:] if current_screen else ""
>                 summary_prompt = (
>                     f"{original_instruction}\n\nCurrent state: {limited_screen}"
>                 )

### 6. technique: Tool output capped at 30000 bytes; on output-length truncation the harness records "[truncated]" and asks the model for a shorter response with fewer commands.
file: `agent.py`
>     def _limit_output_length(self, output: str, max_bytes: int = 30000) -> str:
file: `agent.py`
>                 "ERROR!! Your response was truncated. "
>                 "Please provide a shorter response with fewer commands."

### 7. technique: Prompt caching marks only the 3 most recent messages with ephemeral cache_control for Anthropic models.
file: `anthropic_caching.py`
>     # Add cache_control to the most recent 3 messages
>     for n in range(len(cached_messages)):
>         if n >= len(cached_messages) - 3:

### 8. instance: Tool descriptions carry operational guidance: required analysis/plan fields before commands, prefer short waits and poll, never wait over 60 seconds; prompt demands minimal state changes before completion. (unmeasured)
file: `agent.py`
>     "It is better to set a smaller duration than a longer duration. "
file: `agent.py`
>     "Never wait longer than 60 seconds; prefer to poll to see intermediate result status."
file: `prompt-templates/terminus-kira.txt`
> Before calling task_complete, verify minimal state changes: Re-read the task instructions carefully and identify the absolute minimum set of files that must be created or modified to satisfy the requirements.
