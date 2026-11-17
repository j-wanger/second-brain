---
repo: SWE-agent__mini-swe-agent
url: https://github.com/SWE-agent/mini-swe-agent
commit: 04d809ceab9df28f9adaed044884180159172930
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/faq.md, docs/index.md, docs/models/quickstart.md, src/minisweagent/agents/default.py, src/minisweagent/environments/local.py, src/minisweagent/config/benchmarks/swebench.yaml, src/minisweagent/models/utils/cache_control.py, src/minisweagent/models/utils/actions_toolcall.py, src/minisweagent/models/utils/retry.py, src/minisweagent/models/extra/roulette.py]
---
A deliberately minimal coding agent (about 100 lines for the agent loop) from the SWE-bench/SWE-agent team: bash as the only tool, a linear message history, and stateless subprocess execution, used as a baseline scaffold for evaluating models and for fine-tuning/RL.

## Items

### 1. idea: As models get more capable, special tools and custom interfaces stop paying for themselves; a bash-only, minimal scaffold keeps the model at the centre and avoids overfitting training to one scaffold.
file: `README.md`
> [SWE-agent](https://swe-agent.com/latest/) jump-started the development of AI agents in 2024. Back then, we placed a lot of emphasis on tools and special interfaces for the agent.
> However, one year later, as LMs have become more capable, a lot of this is not needed at all to build a useful agent!
file: `README.md`
> This makes it perfect as a baseline system and for a system that puts the language model (rather than
> the agent scaffold) in the middle of our attention.
file: `README.md`
> - You are doing FT or RL and don't want to overfit to a specific agent scaffold

### 2. finding: The README reports the minimal bash-only agent scores over 74% on SWE-bench Verified; the news log attributes 74% to Gemini 3 Pro.
file: `README.md`
> - **Performant:** Scores >74% on the [SWE-bench verified benchmark](https://www.swebench.com/); starts much faster than Claude Code
file: `docs/index.md`
> * Nov 19: [Gemini 3 Pro reaches 74% on SWE-bench verified with mini-swe-agent!](https://x.com/KLieret/status/1991164693839270372)
limits: none stated in the repo (headline number linked to an external post; no trial count or config given here).

### 3. technique: Every action runs as an independent subprocess (no persistent shell); on timeout the whole process group is killed so no children are orphaned. The FAQ explains persistent shells made termination detection flaky.
file: `src/minisweagent/environments/local.py`
> def _run(command: str, cwd: str, env: dict[str, str], timeout: int) -> subprocess.CompletedProcess[str]:
>     """Like subprocess.run, but kills the whole process group on timeout so no children are orphaned."""
file: `docs/faq.md`
>     1. It's not obvious when a command has terminated. Essentially you're just pasting input into the shell session, and press enter—but when do you stop reading output?
>        We've experimented with various heuristics (watching PIDs, watching for the shell to go back to the prompt, etc.) but all of them were flaky.

### 4. technique: Linear history: each step only appends to the message list, so the trajectory saved to disk is exactly what the model was prompted with (useful for debugging and fine-tuning).
file: `src/minisweagent/agents/default.py`
>     def add_messages(self, *messages: dict) -> list[dict]:
>         self.logger.debug(messages)  # set log level to debug to see
>         self.messages.extend(messages)
>         return list(messages)
file: `README.md`
> - **Has a completely linear history** — every step of the agent just appends to the messages and that's it.
>   So there's no difference between the trajectory and the messages that you pass on to the LM.

### 5. technique: Command output of 10000+ characters is replaced by its first 5000 and last 5000 characters, an elided-character count, and a warning suggesting narrower commands or redirecting to a file.
file: `src/minisweagent/config/benchmarks/swebench.yaml`
>     {% if output.output | length < 10000 -%}
file: `src/minisweagent/config/benchmarks/swebench.yaml`
>     If you really need to see something from the full command's output, you can redirect output to a file and then search in that file.
>     </warning>
>     {%- set elided_chars = output.output | length - 10000 -%}
>     <output_head>
>     {{ output.output[:5000] }}
>     </output_head>

### 6. technique: The loop enforces a step limit, a cost limit (default 3.0), a wall-clock limit, and exits after 3 consecutive format errors; billed-but-unparseable calls are still charged.
file: `src/minisweagent/agents/default.py`
>     cost_limit: float = 3.0
>     """Stop agent after exceeding (!) this cost."""
>     wall_time_limit_seconds: int = 0
>     """Stop agent after this many seconds of wall-clock time. 0 means no limit."""
>     max_consecutive_format_errors: int = 3
file: `src/minisweagent/agents/default.py`
>                 # The call was billed before parsing failed, so query() never got to charge it.
>                 self.cost += e.messages[0].get("extra", {}).get("cost", 0.0)

### 7. technique: The format-error feedback distinguishes an output-token truncation (finish_reason length) from a real malformed tool call, telling the model to respond more concisely instead of re-explaining the format.
file: `src/minisweagent/config/benchmarks/swebench.yaml`
>     {% if finish_reason is defined and (finish_reason == "length" or (finish_reason == "tool_calls" and not has_tool_calls)) -%}
>     Your previous response reached the output token limit (finish_reason={{ finish_reason }}) before you produced a tool call, so it was cut off. Respond more concisely and finish with exactly one bash tool call. If you need to think more, do so briefly.

### 8. technique: Submission is a sentinel string on the first output line that only counts if the command exits 0; the prompt requires creating, inspecting and submitting the patch as separate commands.
file: `src/minisweagent/environments/local.py`
>         if lines and lines[0].strip() == "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT" and output["returncode"] == 0:
file: `src/minisweagent/config/benchmarks/swebench.yaml`
>     - Creating/viewing the patch and submitting it MUST be separate commands (not combined with &&).
>     - If you modify patch.txt after verifying, you SHOULD verify again before submitting.

### 9. technique: A meta-model randomly picks one of several configured models at every call (or interleaves them in a fixed sequence); the docs link a post saying random GPT-5/Sonnet 4 switching boosts performance, with no numbers in the repo.
file: `src/minisweagent/models/extra/roulette.py`
>         """This "meta"-model randomly selects one of the models at every call"""
file: `docs/index.md`
> * Aug 19: [New blogpost: Randomly switching between GPT-5 and Sonnet 4 boosts performance](https://www.swebench.com/post-250820-mini-roulette.html)

### 10. technique: For prompt caching, all cache-control marks are cleared and a single ephemeral mark is placed on the last message each turn, which suits an append-only history.
file: `src/minisweagent/models/utils/cache_control.py`
>     for i_entry, entry in enumerate(reversed(messages)):
>         _clear_cache_control(entry)
>         if i_entry == 0:
>             _set_cache_control(entry)
