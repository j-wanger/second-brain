---
repo: Dicklesworthstone__claude_code_agent_farm
url: https://github.com/Dicklesworthstone/claude_code_agent_farm
commit: d88ba78ea5e50abed8e7f60e2cf00ce678b6375d
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, claude_code_agent_farm.py, prompts/default_prompt.txt, prompts/cooperating_agents_improvement_prompt_for_python_fastapi_postgres.txt]
---
A Python orchestrator that runs many Claude Code (or similar CLI) agents in tmux panes against one repository, feeding them a shared problem list or best-practices guide, scraping each pane for status and context level, and restarting or clearing agents. No measured results are reported.

## Items

### 1. technique: parallel agents share one problems file: each picks random chunks, prepends [COMPLETED] to its lines before working, and each prompt gets a random instance seed so agents start at different places
file: `prompts/default_prompt.txt`
> As you select your chosen problems, mark them as such by prepending the line with [COMPLETED] so we can keep track of which ones have already been processed-- do this up front so there's no risk of forgetting to do it later and wasting time and compute on errors that are already being worked on or which were previously worked on.
file: `claude_code_agent_farm.py`
>         salted_prompt = re.sub(
>             r"random chunks(\b.*?\b)?",
>             lambda m: f"{m.group(0)} (instance-seed {seed})",
>             current_prompt,
>             count=1,
>             flags=re.IGNORECASE,
>         )

### 2. technique: graded recovery ladder per agent: heartbeat older than 120s means a full restart; context at or below the threshold (default 20%) gets a cheap /clear instead; error or idle states get a full restart
file: `claude_code_agent_farm.py`
>         # Stalled heartbeat indicates the pane is likely hung
>         heartbeat_age = self._check_heartbeat_age(agent_id)
>         if heartbeat_age is not None and heartbeat_age > 120:
file: `claude_code_agent_farm.py`
>         # Low-context can often be resolved with /clear instead of a full restart
>         if agent["last_context"] <= self.context_threshold:
>             return "context"
file: `claude_code_agent_farm.py`
>         context_threshold: int = 20,

### 3. technique: context level is read by scraping the agent's terminal for its "Context left until auto-compact" readout, with several fallback regexes
file: `claude_code_agent_farm.py`
>         patterns = [
>             r"Context left until\s*auto-compact:\s*(\d+)%",
>             r"Context remaining:\s*(\d+)%",
>             r"(\d+)%\s*context\s*remaining",
>             r"Context:\s*(\d+)%",
>         ]

### 4. technique: idle timeout adapts to observed work: 3× the median agent cycle time, bounded to 30–600s, after at least 3 cycles
file: `claude_code_agent_farm.py`
>         if len(self.cycle_times) < 3:
>             # Not enough data, use base timeout
>             return self.base_idle_timeout
file: `claude_code_agent_farm.py`
>         # Set timeout to 3x median cycle time, but within reasonable bounds
>         adaptive_timeout = int(median_time * 3)
>         
>         # Enforce minimum and maximum bounds
>         min_timeout = 30  # At least 30 seconds
>         max_timeout = 600  # At most 10 minutes

### 5. technique: per-agent batch size shrinks with remaining work: max(10, remaining lines / agents / 2), capped at the configured chunk size, rewritten into the prompt
file: `claude_code_agent_farm.py`
>         # Calculate optimal chunk size: max(10, total_lines / agents / 2)
>         # This ensures agents have work but not too much per iteration
>         optimal_chunk = max(10, total_lines // self.agents // 2)

### 6. instance: multi-agent coordination done purely in the prompt: agents claim files and features through lock files and a JSON work registry in a shared /coordination/ directory, with stale-lock takeover; the orchestrator code does not enforce it (unmeasured)
file: `README.md`
> The most sophisticated workflow option transforms the agent farm into a coordinated development team capable of complex, strategic improvements. Amazingly, this powerful feature is implemented entire by means of the prompt file! No actual code is needed to effectuate the system; rather, the LLM (particularly Opus 4) is simply smart enough to understand and reliably implement the system autonomously:
file: `prompts/cooperating_agents_improvement_prompt_for_python_fastapi_postgres.txt`
>    - If files/features you want to work on are already locked:
>      - Check the timestamp - if older than 1 hour, consider it stale
file: `prompts/cooperating_agents_improvement_prompt_for_python_fastapi_postgres.txt`
> ### Stale Lock Cleanup:
> - If you find locks older than 2 hours:

Note: the same prompt gives two stale-lock ages (1 hour and 2 hours), and the README's "20+ agents can work productively" claim has no measurement behind it in the repo.

### 7. instance: Claude Code Agent Farm's cooperating-agents mode keeps a shared active-work registry, per-agent lock files and a completed-work log, built entirely from the prompt with no code; the README claims 20+ agents work without conflicts (unmeasured)
file: `README.md`
> The most sophisticated workflow option transforms the agent farm into a coordinated development team capable of complex, strategic improvements. Amazingly, this powerful feature is implemented entire by means of the prompt file! No actual code is needed to effectuate the system; rather, the LLM (particularly Opus 4) is simply smart enough to understand and reliably implement the system autonomously:
file: `README.md`
> /coordination/
> ├── active_work_registry.json     # Central registry of all active work
> ├── completed_work_log.json       # Log of completed tasks  
> ├── agent_locks/                  # Directory for individual agent locks
> │   └── {agent_id}_{timestamp}.lock
> └── planned_work_queue.json       # Queue of planned but not started work
file: `README.md`
> - **Scales Efficiently**: 20+ agents can work productively without stepping on each other
decision: harness-engineering/8 (supports): Agents coordinate through a shared view of actual claimed and completed work, not messages; here the view is upheld by the prompt alone.
