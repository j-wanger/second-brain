---
repo: microsoft__debug-gym
url: https://github.com/microsoft/debug-gym
commit: 3f72ecc400a11752fc68cf08428225b6ba01a99e
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, RESPONSIBLE_AI.md, data/mini_nightmare/mini_nightmare.md, debug_gym/agents/base_agent.py, debug_gym/agents/froggy_agent.py, debug_gym/agents/solution_agent.py, debug_gym/llms/utils.py, debug_gym/llms/base.py, debug_gym/gym/tools/pdb.py, debug_gym/gym/tools/bash.py, debug_gym/gym/terminals/docker.py, scripts/run.py]
---
debug-gym is a Gymnasium-style text environment for LLM coding/debugging agents: tools (pdb, bash, view, edit, grep, eval, submit, MCP) run in Docker or Kubernetes terminals, with example agents, benchmark loaders (SWE-bench, SWE-smith, R2E-Gym, Aider) and trajectory logging.

## Items

### 1. idea: Give debugging agents an interactive debugger (breakpoints, value inspection, ad hoc test runs) rather than only feeding error messages back into the prompt and retrying until no error.
file: `RESPONSIBLE_AI.md`
> Most existing LLM-based debugging agents perform debugging in a static manner, i.e., given a buggy code, they take the error message returned from the terminal and use it as part of the prompt and hope the LLM could correct the bug; they do this iteratively until there is no error message being generated, or exhausts some step budget.  
file: `RESPONSIBLE_AI.md`
> We propose `debug-gym`, a framework that practitioners could equip their debugging agent with interactive debugging tools such as [`pdb`](https://docs.python.org/3/library/pdb.html) (in Python programming language). This enables a more human-like debugging behavior, where debugging agents could interact with `debug-gym`. Specifically, agents can set break points, navigate between break points, print necessary values at break points, or even generate small test functions on the fly while running the buggy code. By doing this, the agent could explore and gather necessary information from the much bigger hidden semantic space represented by the code itself and thus have a better understanding of where the bugs could be.  

### 2. technique: Context-overflow trimming that keeps the system prompt and task message, then the most recent (assistant, tool-result) pairs that fit; orphan messages are dropped so tool calls never lose their results.
file: `debug_gym/llms/utils.py`
>     Priority:
>     1. System message (always kept if present)
>     2. First user message (task description)
>     3. Most recent (assistant, user/tool) pairs
> 
>     Orphan messages (without proper pairing) are dropped.

### 3. technique: Tokenizer-mismatch fallback: pre-trim to the context limit, and if the API still reports context exceeded, shrink the limit by 5% and re-trim, up to 3 retries.
file: `debug_gym/llms/base.py`
>             Strategy:
>             1. Pre-trim if messages exceed context length
>             2. Try to generate
>             3. If API still complains (tokenizer mismatch), reduce limit by 5% and retry
file: `debug_gym/llms/base.py`
>             max_retries = 3
file: `debug_gym/llms/base.py`
>                     current_limit = int(current_limit * 0.95)

### 4. technique: Long observations are trimmed to a token budget (absolute or a percentage of context) by binary search on character positions, cutting the middle by default and marking the cut with an ellipsis; eval output in the system prompt gets 0.8 of context.
file: `debug_gym/llms/utils.py`
>     Since we don't have direct access to tokenizers for all LLMs, this uses binary
>     search on character positions to find approximately where to cut the text.
file: `debug_gym/agents/froggy_agent.py`
>             system_prompt_dict["Evaluation output of current code"] = self.trim_message(
>                 info.eval_observation.observation,
>                 max_length_percentage=0.8,
>                 where="middle",
>             )

### 5. technique: History is rebuilt from scratch each step and optionally capped by step count or token budget, always preserving the first 2 messages (system and instance prompts) and filling backwards from the newest.
file: `debug_gym/agents/base_agent.py`
>         if self.args.max_history_steps_cutoff > 0:
>             # keep at most max_history_steps_cutoff history messages including the first 2 messages (system and instance prompts)
file: `debug_gym/agents/base_agent.py`
>             # Add messages from the end until we exceed the token limit
>             kept_messages = []
>             current_tokens = 0
>             for msg in reversed(remaining):

### 6. technique: Debugger state survives code edits: after a successful edit the pdb session restarts, breakpoints inside the edited span are dropped, later ones are shifted by the line delta and restored; each pdb call also auto-appends `l .` context.
file: `debug_gym/gym/tools/pdb.py`
>                 # if a breakpoint was set within the edited section, remove it
>                 if edit_head <= _line_number <= edit_tail:
>                     del current_breakpoints_state_copy[_key]
>                 # if a breakpoint was set after the edited section, adjust its line number
>                 elif _line_number > edit_tail:
>                     new_line_number = (
>                         _line_number + new_code_length - (edit_tail - edit_head + 1)
>                     )
file: `debug_gym/gym/tools/pdb.py`
>             if self.auto_list and command.split()[0] not in ["l", "list"]:
>                 list_output = self.interact_with_pdb("l .", environment.run_timeout)

### 7. technique: Infrastructure-failure recovery by replay: on an unrecoverable terminal error or agent timeout the trajectory is saved, a fresh environment is created, and the prior LLM actions are replayed before new calls resume.
file: `scripts/run.py`
>             except (UnrecoverableTerminalError, AgentTimeoutException) as e:
file: `scripts/run.py`
>                     # Save trajectory before retry so we can replay actions
>                     save_trajectory(agent, task_path, task_logger)
file: `debug_gym/agents/base_agent.py`
>             replay_actions: List of LLMResponse objects to replay before continuing
>                 with new LLM calls. Used for retry after terminal failures.

### 8. technique: Benchmark-instance sanity check with an oracle agent: assert eval does not resolve before the gold patch, apply the gold patch, submit, and verify the debugger tool responds as expected.
file: `debug_gym/agents/solution_agent.py`
>             assert (
>                 info.resolved is False
>             ), "Eval tool should not resolve before applying the gold patch."
file: `debug_gym/agents/solution_agent.py`
>     def execute_action(self, llm_response, **kwargs):
>         self.env.apply_gold_patch()

### 9. technique: Bounded tool execution: bash commands default to a 30 s timeout clamped to 3600 s, and a timed-out command returns its partial output with a timeout message rather than hanging the agent.
file: `debug_gym/gym/tools/bash.py`
>     DEFAULT_TIMEOUT = 30  # seconds
>     MAX_TIMEOUT = 3600  # 1 hour
file: `debug_gym/gym/terminals/docker.py`
>             timeout_msg = f"Command timed out after {effective_timeout} seconds"
>             if output:
>                 output = f"{timeout_msg}\nPartial output:\n{output}"

### 10. instance: Agent-issued commands are sandboxed in Docker because LLM agents may hallucinate harmful file-system actions. (unmeasured)
file: `RESPONSIBLE_AI.md`
> We design `debug-gym` with two principles in mind, namely safety and extensibility. First, due to its interactive nature, `debug-gym` could receive harmful commands from LLM-based agents (which are prone to fabrication/hallucination) that interact with the file system in an undesirable way (e.g., deleting random files). To prevent such possibilities, we make sure all terminal interaction (i.e., pseudo terminals running debuggers and the test code) are inside a Docker container so the sandbox file system does not have access to the user’s true file system. Second, we understand that users could have different tools for tackling different debugging use cases, we thus make it straightforward for them to import or design their own tools in `debug-gym`.  
