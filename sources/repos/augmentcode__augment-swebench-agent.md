---
repo: augmentcode__augment-swebench-agent
url: https://github.com/augmentcode/augment-swebench-agent
commit: 17d813385f50ec59d58fdfe1576f758ed3daaa4e
studied: 2026-11-16
files_read: [README.md, prompts/system_prompt.py, prompts/instruction.py, prompts/ensembler_prompt.py, tools/agent.py, tools/str_replace_tool.py, tools/sequential_thinking_tool.py, tools/bash_tool.py, utils/llm_client.py, utils/common.py, utils/token_counter.py, majority_vote_ensembler.py, run_agent_on_swebench_problem.py, cli.py]
---
A small open-source coding agent (bash, file editor, sequential-thinking and complete tools) plus a SWE-bench Verified harness and an LLM majority-vote ensembler over multiple candidate patches.

## Items

### 1. finding: 65.4% on SWE-bench Verified with Claude Sonnet 3.7 as the agent driver and OpenAI o1 picking among candidate patches
file: `README.md`
> To achieve a 65.4% success rate on our first-ever SWE-bench submission we combined Claude Sonnet 3.7 as our core driver, along with OpenAI’s o1 as our ensembler. We deferred leveraging our own models to build a strong open-source baseline agent with off-the-shelf models.
file: `README.md`
> - `--num-candidate-solutions`: Number of candidate solutions to generate for each example (default: 8)
limits: none stated; the README does not say how many candidates the submission used, gives no ablation of the ensembler versus a single rollout, and reports one submission (no seeds or trials).

### 2. technique: Once the dialog passes 120_000 estimated tokens, tool outputs and large tool inputs in all but the last 3 turns are replaced by a "re-run tool" placeholder
file: `utils/common.py`
> self.token_budget_to_trigger_truncation = 120_000
>         self.truncate_all_but_N = 3
file: `utils/common.py`
>         for message_list in new_message_lists[: -self.truncate_all_but_N]:
>             for message in message_list:
>                 if isinstance(message, ToolFormattedResult):
>                     message.tool_output = (
>                         "[Truncated...re-run tool if you need to see output again.]"
>                     )
file: `utils/token_counter.py`
>         return len(prompt_chars) // 3
The token count is a characters-divided-by-3 estimate, not a tokenizer. Edit payloads (`file_text`, `old_str`, `new_str`) and `sequential_thinking` thoughts are blanked too.

### 3. technique: Prompt-cache breakpoints are placed on the last 4 messages of every request, the maximum the Anthropic API allows
file: `utils/llm_client.py`
>             # Anthropic supports up to 4 cache breakpoints, so we put them on the last 4 messages.
>             if self.use_caching and idx >= len(messages) - 4:

### 4. technique: An LLM (o1) is shown all candidate diffs for a task and asked to pick the majority-vote solution, returning its index in XML tags that code parses
file: `prompts/ensembler_prompt.py`
> 3. Pick the majority vote solution. Explicitly write the number of one example of the majority vote solution inside XML tags <solution_index>...</solution_index>. Do not put anything inside the XML tags other than the number.
file: `majority_vote_ensembler.py`
>     pattern = r"<solution_index>(\d+)</solution_index>"
The prompt tells the judge each solution has a `<candidate_explanation>` tag, but `build_ensembler_prompt` only takes and emits the diffs, so no explanation is ever supplied.

### 5. technique: Long file views are clipped with an in-band note telling the model to grep for line numbers and retry; the limit was raised from Anthropic's 16000 to 200000 characters
file: `tools/str_replace_tool.py`
> TRUNCATED_MESSAGE: str = "<response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>"
> # original value from Anthropic code
> # MAX_RESPONSE_LEN: int = 16000
> MAX_RESPONSE_LEN: int = 200000

### 6. instance: The task prompt prescribes reproduce-first debugging: write a repro script, enumerate 5-7 candidate causes, narrow to 1-2, add logs to validate before fixing (unmeasured)
file: `prompts/instruction.py`
> 2. Create a script to reproduce the error and execute it with `python <filename.py>` using the BashTool, to confirm the error
> 3. Use the sequential_thinking tool to plan your fix. Reflect on 5-7 different possible sources of the problem, distill those down to 1-2 most likely sources, and then add logs to validate your assumptions before moving onto implementing the actual code fix

### 7. instance: The agent loop allows exactly one tool call per turn and treats a turn with no tool call as task completion, alongside an explicit complete tool (unmeasured)
file: `tools/agent.py`
>                 if len(pending_tool_calls) == 0:
>                     # No tools were called, so assume the task is complete
file: `tools/agent.py`
>                 if len(pending_tool_calls) > 1:
>                     raise ValueError("Only one tool call per turn is supported")
